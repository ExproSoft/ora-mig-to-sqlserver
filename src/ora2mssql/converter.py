"""High-level conversion engine."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Tuple

from .artifacts import Artifact, ArtifactConverter
from .config import ConfigLoader, ConverterConfig
from .datatypes import DataTypeMapper, MappingRule, create_default_mapper
from .errors import Diagnostic
from .functions import FunctionCatalog, Translation, create_default_catalog
from .logging import JsonLogger, merge_contexts
from .plugins.loader import PluginLoader
from .scorecard import Scorecard
from .validation import ValidationContext, ValidationPipeline, confidence_score, syntax_validator


@dataclass(slots=True)
class ConversionResult:
    artifacts: Dict[str, str]
    diagnostics: List[Diagnostic]
    scorecard: Scorecard


class ConversionEngine:
    def __init__(
        self,
        config: ConverterConfig,
        mapper: DataTypeMapper | None = None,
        catalog: FunctionCatalog | None = None,
        logger: JsonLogger | None = None,
    ):
        self.config = config
        self.logger = logger or JsonLogger()
        self.mapper = mapper or create_default_mapper()
        self.catalog = catalog or create_default_catalog()
        self.pipeline = ValidationPipeline()
        self.pipeline.register(syntax_validator)
        self.plugin_loader = PluginLoader(self.logger)
        self._load_plugins()

    def _load_plugins(self) -> None:
        plugins = self.plugin_loader.load(self.config.plugin_paths)
        for plugin in plugins:
            plugin.register_types(self.mapper)
            plugin.register_functions(self.catalog)
            plugin.register_validations(self.pipeline)

    def convert(self, artifacts: Iterable[Artifact]) -> ConversionResult:
        output: Dict[str, str] = {}
        diagnostics: List[Diagnostic] = []
        # Pass schema prefix to the artifact converter
        converter = ArtifactConverter(self.mapper, self.catalog, self.config.schema_prefix)
        for artifact in artifacts:
            self.logger.info("converting_artifact", name=artifact.name)
            converted, artifact_diags = self._convert_artifact(converter, artifact)
            output[artifact.name] = converted
            diagnostics.extend(artifact_diags)
        context = ValidationContext(artifacts=output)
        diagnostics.extend(self.pipeline.run(context))
        score = confidence_score(context)
        scorecard = Scorecard(
            environment=self.config.environment,
            confidence=score,
            diagnostics=context.diagnostics,
        )
        return ConversionResult(artifacts=output, diagnostics=diagnostics, scorecard=scorecard)

    def _convert_artifact(
        self, converter: ArtifactConverter, artifact: Artifact
    ) -> Tuple[str, List[Diagnostic]]:
        body = artifact.oracle_sql.strip()
        # Check the beginning of the SQL without converting to uppercase
        body_upper = body.upper()
        if body_upper.startswith("CREATE VIEW"):
            self.logger.info("artifact_type", type="view", name=artifact.name)
            return converter.convert_view(artifact)
        if body_upper.startswith("CREATE OR REPLACE VIEW"):
            self.logger.info("artifact_type", type="view", name=artifact.name)
            return converter.convert_view(artifact)
        self.logger.info("artifact_type", type="procedure", name=artifact.name)
        return converter.convert_procedure(artifact)