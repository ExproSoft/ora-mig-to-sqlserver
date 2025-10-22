from ora2mssql.datatypes import DataTypeMapper, MappingRule, create_default_mapper
from ora2mssql.errors import Severity


def test_specific_precision_rule_takes_precedence():
    mapper = create_default_mapper()
    target, diagnostics = mapper.resolve("NUMBER", precision=10, scale=2)
    assert target == "DECIMAL(10,2)"
    assert any("Precision/scale honored" in d.message for d in diagnostics)


def test_missing_type_generates_error():
    mapper = DataTypeMapper([])
    target, diagnostics = mapper.resolve("XMLTYPE")
    assert target == "XMLTYPE"
    assert diagnostics[0].severity == Severity.ERROR
    assert diagnostics[0].code == "DATATYPE_UNMAPPED"


def test_custom_rule_can_be_registered():
    mapper = create_default_mapper()
    mapper.register(MappingRule("NUMBER", "INT", condition=lambda meta: meta.get("precision") == 5))
    target, _ = mapper.resolve("NUMBER", precision=5, scale=0)
    assert target == "INT"
