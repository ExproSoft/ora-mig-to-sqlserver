from src.ora2mssql.artifacts import Artifact, ArtifactConverter
from src.ora2mssql.converter import ConversionEngine
from src.ora2mssql.config import ConverterConfig
from src.ora2mssql.datatypes import create_default_mapper
from src.ora2mssql.functions import create_default_catalog

# Read the Task-1909.sql file
with open('output/Task-1909.sql', 'r') as f:
    sql_content = f.read()

print("Original SQL content (first 100 chars):")
print(repr(sql_content[:100]))

# Create an artifact
artifact = Artifact(name="Task-1909", oracle_sql=sql_content)

# Create converter config
config = ConverterConfig(schema_prefix="dbo")

# Create converter
mapper = create_default_mapper()
catalog = create_default_catalog()
converter = ArtifactConverter(mapper, catalog, "dbo")

# Test the conversion
converted, diagnostics = converter.convert_view(artifact)

print("\nConverted SQL (first 200 chars):")
print(repr(converted[:200]))

# Check if the DROP VIEW statement is correct
if "IF OBJECT_ID('V_TEST_RESULT_INTERVALS', 'V')" in converted:
    print("\nSUCCESS: DROP VIEW statement is correct!")
else:
    print("\nERROR: DROP VIEW statement is incorrect!")
    # Show the actual DROP VIEW line
    lines = converted.split('\n')
    for i, line in enumerate(lines):
        if 'IF OBJECT_ID' in line:
            print(f"Line {i}: {line}")
            break