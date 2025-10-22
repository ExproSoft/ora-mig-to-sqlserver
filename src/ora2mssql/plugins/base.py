"""Plugin interfaces."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from ..datatypes import DataTypeMapper
from ..functions import FunctionCatalog
from ..validation import ValidationPipeline


@dataclass(slots=True)
class PluginContext:
    name: str
    version: str


class ConverterPlugin(Protocol):
    def register_types(self, mapper: DataTypeMapper) -> None: ...

    def register_functions(self, catalog: FunctionCatalog) -> None: ...

    def register_validations(self, pipeline: ValidationPipeline) -> None: ...
