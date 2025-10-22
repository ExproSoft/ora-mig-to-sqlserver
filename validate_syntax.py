import os
import re

def validate_sql_file(file_path):
    """Validate SQL syntax with basic checks"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check for common issues
        issues = []
        
        # Check for Oracle-specific syntax that might still be present
        oracle_patterns = [
            (r'NVARCHAR2', 'NVARCHAR2 should be NVARCHAR'),
            (r'NUMBER\s*\(', 'NUMBER should be INT/DECIMAL'),
            (r'\bDUAL\b', 'DUAL is Oracle-specific'),
            (r'\bDECODE\s*\(', 'DECODE is Oracle-specific, use CASE'),
            (r'\bNVL\s*\(', 'NVL is Oracle-specific, use ISNULL/COALESCE'),
            (r'KEEP\s*\(', 'KEEP is Oracle-specific'),
            (r'CONNECT\s+BY', 'CONNECT BY is Oracle-specific'),
            (r'START\s+WITH', 'START WITH is Oracle-specific'),
            (r'\(\s*\+\s*\)', 'Oracle outer join syntax (+) should be LEFT JOIN'),
        ]
        
        for pattern, description in oracle_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                issues.append(f"Possible Oracle-specific syntax: {description}")
        
        # Check for proper statement termination
        if content.strip():
            # Check if file ends with proper terminator
            if not re.search(r'(GO\s*$|;\s*$|/\s*$)', content.strip()):
                issues.append("File doesn't end with proper statement terminator (GO, ;, or /)")
        
        # Check for quoted identifiers that might be problematic
        if re.search(r'"\w+"', content):
            issues.append("Quoted identifiers found, may cause issues in SQL Server")
        
        # Check for CREATE OR REPLACE (Oracle-specific)
        if re.search(r'CREATE\s+OR\s+REPLACE', content, re.IGNORECASE):
            issues.append("CREATE OR REPLACE is Oracle-specific, use DROP/CREATE pattern")
        
        return len(issues) == 0, issues
        
    except Exception as e:
        return False, [f"Error reading file: {str(e)}"]

def main():
    # Directory containing fixed files
    fixed_dir = "output_converted_fixed"
    
    # Check if directory exists
    if not os.path.exists(fixed_dir):
        print(f"Directory {fixed_dir} does not exist")
        return
    
    # Validate each SQL file
    print("Validating SQL files in output_converted_fixed directory...")
    files_with_issues = []
    
    for filename in os.listdir(fixed_dir):
        if filename.endswith('.sql'):
            file_path = os.path.join(fixed_dir, filename)
            is_valid, issues = validate_sql_file(file_path)
            
            print(f"\n=== {filename} ===")
            if is_valid:
                print("✓ Syntax appears valid")
            else:
                print("✗ Issues found:")
                for issue in issues:
                    print(f"  - {issue}")
                files_with_issues.append(filename)
    
    # Summary
    print(f"\n\n=== SUMMARY ===")
    print(f"Total files checked: {len([f for f in os.listdir(fixed_dir) if f.endswith('.sql')])}")
    print(f"Files with issues: {len(files_with_issues)}")
    if files_with_issues:
        print("Files with issues:")
        for filename in files_with_issues:
            print(f"  - {filename}")

if __name__ == "__main__":
    main()