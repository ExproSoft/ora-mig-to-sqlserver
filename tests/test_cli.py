import pytest

from ora2mssql import cli


def test_collect_artifacts_accepts_directory(tmp_path):
    input_dir = tmp_path / "inputs"
    nested = input_dir / "views"
    nested.mkdir(parents=True)
    sql_file = nested / "sample_view.sql"
    sql_file.write_text("CREATE VIEW v AS SELECT 1 FROM dual;", encoding="utf-8")

    artifacts = cli.collect_artifacts([input_dir])

    assert len(artifacts) == 1
    assert artifacts[0].name == "views_sample_view"
    assert "CREATE VIEW" in artifacts[0].oracle_sql


def test_collect_artifacts_missing_path(tmp_path):
    missing = tmp_path / "does_not_exist.sql"
    with pytest.raises(FileNotFoundError):
        cli.collect_artifacts([missing])
