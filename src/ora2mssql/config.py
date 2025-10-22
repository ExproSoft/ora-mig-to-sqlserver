"""Hierarchical configuration loader."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Iterable, Mapping, MutableMapping, Optional


@dataclass(slots=True)
class ConverterConfig:
    data_type_defaults: Dict[str, Any] = field(default_factory=dict)
    feature_flags: Dict[str, bool] = field(default_factory=dict)
    plugin_paths: list[str] = field(default_factory=list)
    confidence_threshold: float = 0.75
    environment: str = "default"
    schema_prefix: str = ""  # Add schema prefix configuration


class ConfigLoader:
    """Loads configuration from layered sources."""

    def __init__(self, *layers: Mapping[str, Any]):
        self.layers = list(layers)

    @staticmethod
    def from_files(*paths: Path) -> "ConfigLoader":
        layers: list[Dict[str, Any]] = []
        for path in paths:
            if not path.exists():
                continue
            with path.open("r", encoding="utf-8") as handle:
                layers.append(json.load(handle))
        return ConfigLoader(*layers)

    def merge(self) -> ConverterConfig:
        merged: Dict[str, Any] = {}
        for layer in self.layers:
            merged.update(layer)
        data_type_defaults = merged.get("data_type_defaults", {})
        feature_flags = merged.get("feature_flags", {})
        plugin_paths = merged.get("plugin_paths", [])
        confidence_threshold = merged.get("confidence_threshold", 0.75)
        environment = merged.get("environment", "default")
        schema_prefix = merged.get("schema_prefix", "")  # Get schema prefix from config
        return ConverterConfig(
            data_type_defaults=dict(data_type_defaults),
            feature_flags=dict(feature_flags),
            plugin_paths=list(plugin_paths),
            confidence_threshold=float(confidence_threshold),
            environment=str(environment),
            schema_prefix=str(schema_prefix),  # Include schema prefix in config
        )

    @staticmethod
    def overlay(base: Mapping[str, Any], override: Optional[Mapping[str, Any]]) -> Dict[str, Any]:
        merged = dict(base)
        if not override:
            return merged
        for key, value in override.items():
            if isinstance(value, Mapping) and isinstance(base.get(key), Mapping):
                merged[key] = ConfigLoader.overlay(base[key], value)
            else:
                merged[key] = value
        return merged