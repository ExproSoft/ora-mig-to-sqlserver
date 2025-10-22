import re

# Read the Import.sql file
with open('output_converted_final/Import.sql', 'r') as f:
    sql_content = f.read()

print("Original content:")
print(sql_content)

# Fix INSERT statements - remove the extra schema prefix
sql_content = re.sub(r'INSERT INTO "[^"]+"\.', 'INSERT INTO ', sql_content)

print("\nFixed content:")
print(sql_content)

# Write the fixed content back
with open('output_converted_final/Import_fixed.sql', 'w') as f:
    f.write(sql_content)

print("\nFixed file written to output_converted_final/Import_fixed.sql")