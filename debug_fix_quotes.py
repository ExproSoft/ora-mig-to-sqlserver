import re

# Read the Task-1909.sql file
with open('output_converted_final/Task-1909.sql', 'r') as f:
    sql_content = f.read()

print("Original content (first 300 chars):")
print(repr(sql_content[:300]))

# Fix quoted identifiers in CREATE VIEW statement
# Remove quotes from view name and column names
sql_content = re.sub(r'CREATE VIEW (\w+\.)"([^"]+)" \(', r'CREATE VIEW \1\2 (', sql_content)
sql_content = re.sub(r'"([^"]+)"([,\)])', r'\1\2', sql_content)

print("\nFixed content (first 300 chars):")
print(repr(sql_content[:300]))

# Write the fixed content back
with open('output_converted_final/Task-1909_fixed.sql', 'w') as f:
    f.write(sql_content)

print("\nFixed file written to output_converted_final/Task-1909_fixed.sql")