import re

def test_replace_create_or_replace(match):
    full_match = match.group(0)
    prefix = match.group(1)  # CREATE OR REPLACE VIEW
    full_view_name = match.group(2)  # The full view name including schema
    
    # Extract just the view name without schema
    # Split by dots and take the last part
    parts = full_view_name.split('.')
    view_name = parts[-1]  # Get the last part (the actual view name)
    
    # Remove quotes if present
    clean_view_name = view_name.strip('"')
    
    # Create the DROP statement and CREATE statement
    drop_statement = f"IF OBJECT_ID('{clean_view_name}', 'V') IS NOT NULL DROP VIEW {clean_view_name};"
    create_statement = f"{prefix} {full_view_name}"
    
    return f"{drop_statement}\nGO\n{create_statement}"

# Test the regex pattern
sql = '''CREATE OR REPLACE VIEW WIMS_AT."V_TEST_RESULT_INTERVALS" ("DEACTIVATED", "TEST_ID", "TEST_TYPE_ID", "TEST_TYPE", "SCHEDULED_PM", "ID", "NAME", "STRING", "ITEM_VALVE", "TAG_NUMBER", "PM_NUMBER", "LOCATION", "PM_TYPE", "INTERVAL", "INTERVAL_REMARK", "DAYS_TO_NEXT_TEST", "LAST_TEST_DATE", "LAST_TEST", "SEVERITY", "LAST_TEST_REMARK") AS'''

# Test the new regex pattern
pattern = r'(CREATE\s+OR\s+REPLACE\s+VIEW)\s+((?:[a-zA-Z_][a-zA-Z0-9_]*\.)?(?:\"[^\"]+\"|[a-zA-Z_][a-zA-Z0-9_]*))'
match = re.search(pattern, sql, re.IGNORECASE)

if match:
    print('Match found!')
    print('Group 0:', repr(match.group(0)))
    print('Group 1:', repr(match.group(1)))
    print('Group 2:', repr(match.group(2)))
    
    # Show the parts split by dot
    parts = match.group(2).split('.')
    print('Parts:', parts)
    print('View name:', parts[-1])
    print('Clean view name:', parts[-1].strip('"'))
    
    # Test the replacement function
    result = test_replace_create_or_replace(match)
    print('\nReplacement result:')
    print(result)
else:
    print('No match found')