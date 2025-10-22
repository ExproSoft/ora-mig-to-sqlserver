"""Test script to verify CLI functionality."""

from pathlib import Path
from src.ora2mssql.config import ConfigLoader
from src.ora2mssql.converter import ConversionEngine
from src.ora2mssql.artifacts import Artifact
from src.ora2mssql.logging import JsonLogger

# Load configuration
config_loader = ConfigLoader.from_files(Path("test_config.json"))
config = config_loader.merge()

print(f"Schema prefix from config: '{config.schema_prefix}'")

# Create conversion engine
logger = JsonLogger()
engine = ConversionEngine(config=config, logger=logger)

# Create test artifact
artifact = Artifact(name="test", oracle_sql="""CREATE PROCEDURE update_employee AS
BEGIN
  UPDATE employees SET last_updated = SYSDATE;
EXCEPTION
  WHEN OTHERS THEN
    NULL;
END;""")

# Convert artifact
result = engine.convert([artifact])

print("Converted SQL:")
print(result.artifacts["test"])