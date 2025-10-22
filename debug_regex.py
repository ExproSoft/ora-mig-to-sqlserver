import re

# Test the regex patterns
sql = 'INSERT INTO WIMS_AT."IMPORT_CATEGORY_TYPE" (ID, DESCRIPTION, ORDERBY) VALUES (\'1\', N\'Pressure Import\', \'1\');'

schema_prefix = 'dbo'

# First pattern - remove existing schema prefixes
sql_after_remove = re.sub(
    rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.("[^"]+")',
    rf'INSERT INTO \1',
    sql,
    flags=re.IGNORECASE
)
print(f"After remove pattern 1: {sql_after_remove}")

# Second pattern - remove existing schema prefixes (without quotes)
sql_after_remove2 = re.sub(
    rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.([a-zA-Z_][a-zA-Z0-9_]*)',
    rf'INSERT INTO \1',
    sql_after_remove,
    flags=re.IGNORECASE
)
print(f"After remove pattern 2: {sql_after_remove2}")

# Third pattern - add schema prefix (with quotes)
sql_after_add = re.sub(
    rf'INSERT INTO\s+("[^"]+")',
    rf'INSERT INTO {schema_prefix}.\1',
    sql_after_remove2,
    flags=re.IGNORECASE
)
print(f"After add pattern 1: {sql_after_add}")

# Fourth pattern - add schema prefix (without quotes)
sql_after_add2 = re.sub(
    rf'INSERT INTO\s+([a-zA-Z_][a-zA-Z0-9_]*)',
    rf'INSERT INTO {schema_prefix}.\1',
    sql_after_add,
    flags=re.IGNORECASE
)
print(f"After add pattern 2: {sql_after_add2}")