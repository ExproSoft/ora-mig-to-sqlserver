import re

# Read the Task-DC.sql file
with open('output_converted_final/Task-DC.sql', 'r') as f:
    sql_content = f.read()

print("Original content (first 500 chars):")
print(repr(sql_content[:500]))

# Fix the outer join conversion issue
# The pattern "treastype.id  IS NULL OR  tvt.id AND treastype.id  = result.TEST_REASON_TYPE_ID" is incorrect
# It should be a proper LEFT JOIN
sql_content = re.sub(r'AND treastype\.id  IS NULL OR  tvt\.id\s+AND treastype\.id  = result\.TEST_REASON_TYPE_ID', 
                     r'AND treastype.id (+) = result.TEST_REASON_TYPE_ID', sql_content)

# But we need to convert the Oracle outer join syntax properly
# Let's revert to the original and convert it correctly
sql_content = re.sub(r'AND treastype\.id  IS NULL OR  tvt\.id\s+AND treastype\.id  = result\.TEST_REASON_TYPE_ID', 
                     r'AND result.TEST_REASON_TYPE_ID = treastype.id', sql_content)

# Fix quoted identifiers in the final SELECT statement
sql_content = re.sub(r'select "([^"]+)"([,\)])', r'select \1\2', sql_content)
sql_content = re.sub(r'"([^"]+)"\.', r'\1.', sql_content)

print("\nFixed content (first 500 chars):")
print(repr(sql_content[:500]))

# Write the fixed content back
with open('output_converted_final/Task-DC_fixed.sql', 'w') as f:
    f.write(sql_content)

print("\nFixed file written to output_converted_final/Task-DC_fixed.sql")