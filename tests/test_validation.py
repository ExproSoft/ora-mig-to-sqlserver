import sys
import types

from ora2mssql.artifacts import Artifact
from ora2mssql.config import ConverterConfig
from ora2mssql.converter import ConversionEngine
from ora2mssql.datatypes import MappingRule
from ora2mssql.functions import Translation
from ora2mssql.validation import ValidationContext, syntax_validator


class SamplePlugin:
    def register_types(self, mapper):
        mapper.register(MappingRule("XMLTYPE", "XML"))

    def register_functions(self, catalog):
        catalog.register(Translation("CUSTOM_FUNC", lambda args: "CUSTOM()"))

    def register_validations(self, pipeline):
        pipeline.register(lambda context: [])


def register():
    return SamplePlugin()


module = types.ModuleType("sample_plugin")
module.register = register
sys.modules[module.__name__] = module


def test_conversion_engine_runs_pipeline():
    config = ConverterConfig(plugin_paths=[module.__name__])
    engine = ConversionEngine(config)
    input_artifact = Artifact(name="test_view", oracle_sql="CREATE VIEW v AS SELECT NVL(col, 0) FROM dual;")
    result = engine.convert([input_artifact])
    assert "test_view" in result.artifacts
    assert result.scorecard.confidence <= 1.0
    assert result.diagnostics


def test_syntax_validator_flags_invalid_artifact():
    context = ValidationContext(artifacts={"bad": "SELECT 1"})
    diagnostics = list(syntax_validator(context))
    assert diagnostics[0].code == "VALIDATION_MISSING_CREATE"
