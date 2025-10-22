import re

# Test the regex patterns with the actual content from Import.sql
sql = '''CREATE TABLE dbo.IMPORT_CATEGORY_TYPE
(
  ID INT
, DESCRIPTION NVARCHAR(255)
, ORDERBY INT
); 
GO
INSERT INTO dbo."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES ('1', N'Pressure Import', '1');
INSERT INTO dbo."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES ('2', N'NVision Import', '2');
INSERT INTO dbo."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES ('3', N'Import Tool', '3');
INSERT INTO dbo."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES ('4', N'PI Data Import', '4');
INSERT INTO dbo."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES ('5', N'Corrosion Log', '5');
GO'''

schema_prefix = 'dbo'

print("Original SQL:")
print(sql)
print("\n" + "="*50 + "\n")

# First, remove any existing schema prefixes (both with and without quoted identifiers)
sql_after_remove = re.sub(
    rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.("[^"]+")',
    rf'INSERT INTO \1',
    sql,
    flags=re.IGNORECASE
)
print("After removing schema prefixes (with quotes):")
print(sql_after_remove)
print("\n" + "="*50 + "\n")

sql_after_remove2 = re.sub(
    rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.([a-zA-Z_][a-zA-Z0-9_]*)',
    rf'INSERT INTO \1',
    sql_after_remove,
    flags=re.IGNORECASE
)
print("After removing schema prefixes (without quotes):")
print(sql_after_remove2)
print("\n" + "="*50 + "\n")

# Remove quotes from table names
sql_after_remove_quotes = re.sub(
    rf'INSERT INTO\s+("[^"]+")',
    rf'INSERT INTO \1',
    sql_after_remove2,
    flags=re.IGNORECASE
)
print("After removing quotes from INSERT INTO:")
print(sql_after_remove_quotes)
print("\n" + "="*50 + "\n")

# Remove quotes from the table names (replace quoted identifiers with unquoted ones)
sql_after_remove_all_quotes = re.sub(
    r'"([^"]+)"',
    r'\1',
    sql_after_remove_quotes
)
print("After removing all quotes:")
print(sql_after_remove_all_quotes)
print("\n" + "="*50 + "\n")

# Then add the correct schema prefix
# Handle INSERT INTO statements without quoted identifiers that don't already have a schema prefix
sql_after_add = re.sub(
    rf'INSERT INTO\s+([a-zA-Z_][a-zA-Z0-9_]*)(?=\s|$)',
    rf'INSERT INTO {schema_prefix}.\1',
    sql_after_remove_all_quotes,
    flags=re.IGNORECASE
)
print("After adding schema prefix:")
print(sql_after_add)