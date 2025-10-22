import re

# Test the regex pattern for procedures
sql = """CREATE PROCEDURE update_employee AS
BEGIN
  UPDATE employees SET last_updated = SYSDATE;
EXCEPTION
  WHEN OTHERS THEN
    NULL;
END;"""

schema_prefix = "dbo"

# Test the regex
result = re.sub(
    r'(CREATE(?:\s+OR\s+REPLACE)?\s+(?:PROCEDURE|FUNCTION|PACKAGE|TRIGGER)\s+)([a-zA-Z_][a-zA-Z0-9_]*)',
    rf'\1{schema_prefix}.\2',
    sql,
    flags=re.IGNORECASE
)

print("Original:")
print(sql)
print("\nResult:")
print(result)