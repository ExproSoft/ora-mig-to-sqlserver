"""Plugin discovery and loading."""

from __future__ import annotations

import importlib
from pathlib import Path
from types import ModuleType
from typing import Iterable, List

from .base import ConverterPlugin, PluginContext
from ..logging import JsonLogger


class PluginLoader:
    def __init__(self, logger: JsonLogger | None = None):
        self.logger = logger or JsonLogger()

    def load(self, plugin_paths: Iterable[str]) -> List[ConverterPlugin]:
        plugins: List[ConverterPlugin] = []
        for path in plugin_paths:
            module = self._import_module(path)
            if not module:
                continue
            plugin = self._resolve_plugin(module)
            if plugin:
                plugins.append(plugin)
                self.logger.info("plugin_loaded", module=path)
        return plugins

    def _import_module(self, dotted_path: str) -> ModuleType | None:
        try:
            return importlib.import_module(dotted_path)
        except Exception as exc:  # pragma: no cover - logged path
            self.logger.error("plugin_import_failed", module=dotted_path, error=str(exc))
            return None

    def _resolve_plugin(self, module: ModuleType) -> ConverterPlugin | None:
        factory = getattr(module, "register", None)
        if callable(factory):
            plugin = factory()
            missing = [
                attr
                for attr in ("register_types", "register_functions", "register_validations")
                if not hasattr(plugin, attr)
            ]
            if missing:
                self.logger.warning("plugin_incomplete", module=module.__name__, missing=missing)
                return None
            return plugin  # type: ignore[return-value]
        self.logger.warning("plugin_missing_register", module=module.__name__)
        return None
