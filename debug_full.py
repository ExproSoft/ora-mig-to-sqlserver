import re

# Test the full procedure conversion
sql = """CREATE PROCEDURE update_employee AS
BEGIN
  UPDATE employees SET last_updated = SYSDATE;
EXCEPTION
  WHEN OTHERS THEN
    NULL;
END;"""

schema_prefix = "dbo"

print("Original SQL:")
print(repr(sql))

# Apply schema prefix
body = sql
if schema_prefix:
    # Replace CREATE statements with schema prefix
    # Match CREATE followed by optional OR REPLACE, then object type and a name that doesn't contain a dot
    body = re.sub(
        r'(CREATE(?:\s+OR\s+REPLACE)?\s+(?:PROCEDURE|FUNCTION|PACKAGE|TRIGGER)\s+)([a-zA-Z_][a-zA-Z0-9_]*)',
        rf'\1{schema_prefix}.\2',
        body,
        flags=re.IGNORECASE
    )

print("\nAfter schema prefix:")
print(repr(body))

# Apply other conversions
body = body.replace("EXCEPTION", "BEGIN CATCH")

print("\nFinal result:")
print(body)