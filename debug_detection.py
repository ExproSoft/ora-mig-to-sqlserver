# Read the Task-1909.sql file
with open('output/Task-1909.sql', 'r') as f:
    sql_content = f.read()

print("Original SQL content (first 100 chars):")
print(repr(sql_content[:100]))

# Test the detection logic
body = sql_content.strip()
body_upper = body.upper()

print(f"\nbody_upper: {repr(body_upper[:50])}")
print(f"Starts with 'CREATE VIEW': {body_upper.startswith('CREATE VIEW')}")
print(f"Starts with 'CREATE OR REPLACE VIEW': {body_upper.startswith('CREATE OR REPLACE VIEW')}")

# Let's see what the stripped content looks like
print(f"\nStripped body (first 100 chars): {repr(body[:100])}")