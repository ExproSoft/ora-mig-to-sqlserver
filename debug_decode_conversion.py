from src.ora2mssql.artifacts import Artifact
from src.ora2mssql.converter import ArtifactConverter
from src.ora2mssql.datatypes import create_default_mapper
from src.ora2mssql.functions import create_default_catalog

# Read the Task-DC.sql file
with open('output/Task-DC.sql', 'r') as f:
    sql_content = f.read()

print("Original SQL content (first 500 chars):")
print(repr(sql_content[:500]))

# Look for the specific DECODE pattern we're trying to fix
if 'DECODE(section_count.NO_OF_SECTIONS, 2, DECODE(st.ID, 1, \'Tubing\', st.Description), st.DESCRIPTION)' in sql_content:
    print("\nFound the complex nested DECODE pattern!")

# Create an artifact
artifact = Artifact(name="Task-DC", oracle_sql=sql_content)

# Create converter
mapper = create_default_mapper()
catalog = create_default_catalog()
converter = ArtifactConverter(mapper, catalog, "dbo")

# Test the full conversion
converted, diagnostics = converter.convert_view(artifact)

print("\nConverted SQL (first 500 chars):")
print(repr(converted[:500]))

# Check if the DECODE statement was converted properly
if 'CASE WHEN section_count.NO_OF_SECTIONS = 2 THEN' in converted:
    print("\nSUCCESS: DECODE statement was converted to CASE!")
else:
    print("\nERROR: DECODE statement was not converted properly!")
    
# Show the section where the DECODE should be
lines = converted.split('\n')
for i, line in enumerate(lines):
    if 'SECTION' in line and ('CASE' in line or 'DECODE' in line):
        print(f"Line {i}: {line}")
        # Show a few surrounding lines for context
        for j in range(max(0, i-2), min(len(lines), i+3)):
            if j != i:
                print(f"Line {j}: {lines[j]}")
        break