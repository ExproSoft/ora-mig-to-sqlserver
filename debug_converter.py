from src.ora2mssql.artifacts import Artifact
from src.ora2mssql.converter import ArtifactConverter
from src.ora2mssql.datatypes import create_default_mapper
from src.ora2mssql.functions import create_default_catalog

# Read the Task-1909.sql file
with open('output/Task-1909.sql', 'r') as f:
    sql_content = f.read()

print("Original SQL content:")
print(repr(sql_content[:100]))

# Create an artifact
artifact = Artifact(name="Task-1909", oracle_sql=sql_content)

# Create converter
mapper = create_default_mapper()
catalog = create_default_catalog()
converter = ArtifactConverter(mapper, catalog, "dbo")

# Test just the _convert_create_or_replace function
print("\nTesting _convert_create_or_replace function:")
test_sql = '  CREATE OR REPLACE VIEW WIMS_AT."V_TEST_RESULT_INTERVALS" ("DEACTIVATED", "TEST_ID", "TEST_TYPE_ID", "TEST_TYPE", "SCHEDULED_PM", "ID", "NAME", "STRING", "ITEM_VALVE", "TAG_NUMBER", "PM_NUMBER", "LOCATION", "PM_TYPE", "INTERVAL", "INTERVAL_REMARK", "DAYS_TO_NEXT_TEST", "LAST_TEST_DATE", "LAST_TEST", "SEVERITY", "LAST_TEST_REMARK") AS'
result = converter._convert_create_or_replace(test_sql)
print(result)