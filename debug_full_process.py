from src.ora2mssql.artifacts import Artifact, ArtifactConverter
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
converter = ArtifactConverter(mapper, catalog, config.schema_prefix)

# Test the full conversion process as it would happen in the converter
body = artifact.oracle_sql.strip()
print(f"\nStripped body (first 100 chars): {repr(body[:100])}")

# Apply schema prefix if specified
if config.schema_prefix:
    # Add schema prefix to CREATE statements
    print("\n--- Testing schema prefixing ---")
    original_body = body
    body = converter._add_schema_prefix_to_create_statements(body)
    print(f"Original: {repr(original_body.split()[0:10])}")
    print(f"After schema prefixing: {repr(body.split()[0:10])}")
    
    # Add schema prefix to object references in the SQL
    body = converter._add_schema_prefix_to_references(body)
    print(f"After reference prefixing (first 200 chars): {repr(body[:200])}")

# Apply Oracle to SQL Server conversions
print("\n--- Testing Oracle to SQL Server conversion ---")
body = converter._convert_oracle_to_sqlserver(body)
print(f"After Oracle to SQL Server conversion (first 200 chars): {repr(body[:200])}")

# Check if the DROP VIEW statement is correct
if "IF OBJECT_ID('V_TEST_RESULT_INTERVALS', 'V')" in body:
    print("\nSUCCESS: DROP VIEW statement is correct!")
else:
    print("\nERROR: DROP VIEW statement is incorrect!")
    # Show the actual DROP VIEW line
    lines = body.split('\n')
    for i, line in enumerate(lines):
        if 'IF OBJECT_ID' in line:
            print(f"Line {i}: {line}")
            break