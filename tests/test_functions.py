from ora2mssql.functions import FunctionCatalog, Translation, create_default_catalog


def test_decode_translates_to_case():
    catalog = create_default_catalog()
    result, diagnostics = catalog.translate("DECODE", "status", "'A'", "1", "'B'", "2", "0")
    assert result.startswith("CASE WHEN status = 'A' THEN 1")
    assert any("CASE" in d.message for d in diagnostics)


def test_unknown_function_returns_error():
    catalog = FunctionCatalog([])
    _, diagnostics = catalog.translate("FOO", "bar")
    assert diagnostics[0].code == "FUNCTION_UNSUPPORTED"


def test_custom_translation_registered():
    catalog = FunctionCatalog([])
    catalog.register(Translation("CUSTOM", lambda args: "CUSTOM_CALL"))
    result, _ = catalog.translate("CUSTOM", "x")
    assert result == "CUSTOM_CALL"
