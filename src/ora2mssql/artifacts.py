"""Conversion of views and procedures."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple
import re

from .datatypes import DataTypeMapper
from .errors import Diagnostic, Severity
from .functions import FunctionCatalog


@dataclass(slots=True)
class Artifact:
    name: str
    oracle_sql: str


class ArtifactConverter:
    def __init__(self, mapper: DataTypeMapper, catalog: FunctionCatalog, schema_prefix: str = ""):
        self.mapper = mapper
        self.catalog = catalog
        self.schema_prefix = schema_prefix

    def convert_view(self, artifact: Artifact) -> Tuple[str, List[Diagnostic]]:
        diagnostics: List[Diagnostic] = []
        # Apply schema prefix if specified
        converted = artifact.oracle_sql
        if self.schema_prefix:
            # Add schema prefix to CREATE statements
            converted = self._add_schema_prefix_to_create_statements(converted)
            
            # Add schema prefix to object references in the SQL
            converted = self._add_schema_prefix_to_references(converted)
        
        # Apply Oracle to SQL Server conversions
        converted = self._convert_oracle_to_sqlserver(converted)
        
        diagnostics.append(
            Diagnostic(
                code="VIEW_CONVERSION_INFO",
                message=f"View {artifact.name} converted using heuristics.",
                severity=Severity.WARNING,
            )
        )
        return converted, diagnostics

    def convert_procedure(self, artifact: Artifact) -> Tuple[str, List[Diagnostic]]:
        diagnostics: List[Diagnostic] = []
        # Apply schema prefix if specified
        body = artifact.oracle_sql
        if self.schema_prefix:
            # Add schema prefix to CREATE statements
            body = self._add_schema_prefix_to_create_statements(body)
            
            # Add schema prefix to object references in the SQL
            body = self._add_schema_prefix_to_references(body)
        
        # Apply Oracle to SQL Server conversions
        body = self._convert_oracle_to_sqlserver(body)
        
        diagnostics.append(
            Diagnostic(
                code="PROC_CONVERSION_NOTE",
                message=f"Procedure {artifact.name} converted with placeholder error handling.",
                severity=Severity.WARNING,
            )
        )
        return body, diagnostics

    def _convert_oracle_to_sqlserver(self, sql: str) -> str:
        """Convert Oracle-specific syntax to SQL Server equivalents."""
        # Convert NVL to ISNULL (SQL Server equivalent)
        sql = re.sub(r'\bNVL\s*\(\s*([^,]+)\s*,\s*([^)]+)\s*\)', r'ISNULL(\1, \2)', sql, flags=re.IGNORECASE)
        
        # Convert DECODE to CASE statement
        sql = self._convert_decode_to_case(sql)
        
        # Replace SYSDATE with GETDATE()
        sql = re.sub(r'\bSYSDATE\b', 'GETDATE()', sql, flags=re.IGNORECASE)
        
        # Remove Oracle-specific "/" terminators and replace with GO
        sql = re.sub(r'^\s*/\s*$', 'GO', sql, flags=re.MULTILINE)
        
        # Replace dual table with equivalent
        sql = re.sub(r'\bdual\b', '(SELECT 1 AS dummy)', sql, flags=re.IGNORECASE)
        
        # Fix Oracle UNION with dual - remove the subquery wrapper around SELECT 1 AS dummy
        sql = re.sub(r'\bunion\s+select\s+([^\s]+)\s+from\s+\(\s*SELECT\s+1\s+AS\s+dummy\s*\)', r' union select \1', sql, flags=re.IGNORECASE)
        
        # Convert CREATE OR REPLACE to CREATE or ALTER
        sql = self._convert_create_or_replace(sql)
        
        # Convert Oracle data types
        sql = self._convert_oracle_datatypes(sql)
        
        # Convert COMMENT ON syntax to SQL Server equivalent
        sql = self._convert_comment_syntax(sql)
        
        # Remove COMMIT statements as they may not be needed in this context
        sql = re.sub(r'^\s*commit\s*;\s*$', '', sql, flags=re.MULTILINE | re.IGNORECASE)
        
        # Fix schema prefixing issues
        sql = self._fix_schema_prefixing(sql)
        
        # Convert Oracle-specific KEEP syntax
        sql = self._convert_oracle_keep_syntax(sql)
        
        # Convert Oracle outer join syntax (+) to SQL Server LEFT JOIN syntax
        sql = self._convert_oracle_outer_join(sql)
        
        # Convert Oracle-specific keywords and syntax
        sql = self._convert_oracle_keywords(sql)
        
        # Fix table creation statements with Oracle-specific syntax
        sql = self._fix_table_creation(sql)
        
        # Fix INSERT statements with quoted identifiers
        sql = self._fix_insert_statements(sql)
        
        # Fix negative aggregate functions (e.g., -max())
        sql = re.sub(r'select\s+-\s*(max|min|avg|sum)\(', r'select -\1(', sql, flags=re.IGNORECASE)
        
        return sql

    def _fix_table_creation(self, sql: str) -> str:
        """Fix Oracle-specific table creation syntax for SQL Server."""
        # Remove Oracle-specific "/" after table creation
        sql = re.sub(r';\s*/\s*$', ';', sql, flags=re.MULTILINE)
        return sql

    def _fix_insert_statements(self, sql: str) -> str:
        """Fix INSERT statements with quoted identifiers and schema prefixing."""
        # Remove quotes from table names in INSERT statements and add schema prefix
        if self.schema_prefix:
            # First, remove any existing schema prefixes (both with and without quoted identifiers)
            sql = re.sub(
                rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.("[^"]+")',
                rf'INSERT INTO \1',
                sql,
                flags=re.IGNORECASE
            )
            sql = re.sub(
                rf'INSERT INTO\s+[a-zA-Z_][a-zA-Z0-9_]*\.([a-zA-Z_][a-zA-Z0-9_]*)',
                rf'INSERT INTO \1',
                sql,
                flags=re.IGNORECASE
            )
            # Remove quotes from table names
            sql = re.sub(
                rf'INSERT INTO\s+("[^"]+")',
                rf'INSERT INTO \1',
                sql,
                flags=re.IGNORECASE
            )
            # Remove quotes from the table names (replace quoted identifiers with unquoted ones)
            sql = re.sub(
                r'"([^"]+)"',
                r'\1',
                sql
            )
            # Then add the correct schema prefix
            # Handle INSERT INTO statements without quoted identifiers that don't already have a schema prefix
            sql = re.sub(
                rf'INSERT INTO\s+([a-zA-Z_][a-zA-Z0-9_]*)(?=\s|$)',
                rf'INSERT INTO {self.schema_prefix}.\1',
                sql,
                flags=re.IGNORECASE
            )
        return sql

    def _convert_oracle_keep_syntax(self, sql: str) -> str:
        """Convert Oracle KEEP (DENSE_RANK ...) syntax to SQL Server equivalent."""
        # This is a simplified conversion - a full implementation would be more complex
        # For now, we'll just remove the KEEP syntax and use a simpler approach
        sql = re.sub(r'\s+keep\s*\(.*?\)', '', sql, flags=re.IGNORECASE)
        return sql

    def _convert_oracle_outer_join(self, sql: str) -> str:
        """Convert Oracle outer join syntax (+) to SQL Server LEFT JOIN syntax."""
        # This is a simplified conversion - a full implementation would require parsing the query structure
        # For now, we'll replace common patterns
        
        # Replace Oracle outer join syntax with SQL Server equivalent
        # This is a basic conversion that may need refinement for complex queries
        sql = re.sub(r'([^=]+)\s*\(\s*\+\s*\)\s*=\s*([^,]+)', r'\1 IS NULL OR \1 = \2', sql, flags=re.IGNORECASE)
        sql = re.sub(r'([^=]+)\s*=\s*\(\s*\+\s*\)\s*([^,]+)', r'\2 IS NULL OR \1 = \2', sql, flags=re.IGNORECASE)
        return sql

    def _convert_oracle_keywords(self, sql: str) -> str:
        """Convert Oracle-specific keywords to SQL Server equivalents."""
        # Convert VARCHAR2 to VARCHAR
        sql = re.sub(r'\bVARCHAR2\b', 'VARCHAR', sql, flags=re.IGNORECASE)
        
        # Convert NVARCHAR2 to NVARCHAR
        sql = re.sub(r'\bNVARCHAR2\b', 'NVARCHAR', sql, flags=re.IGNORECASE)
        
        # Convert CLOB to VARCHAR(MAX)
        sql = re.sub(r'\bCLOB\b', 'VARCHAR(MAX)', sql, flags=re.IGNORECASE)
        
        # Convert BLOB to VARBINARY(MAX)
        sql = re.sub(r'\bBLOB\b', 'VARBINARY(MAX)', sql, flags=re.IGNORECASE)
        
        # Convert NUMBER to appropriate SQL Server types
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*,\s*0\s*\)', r'INT', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*\)', r'INT', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)', r'DECIMAL(\1,\2)', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\b', r'INT', sql, flags=re.IGNORECASE)
        
        return sql

    def _fix_schema_prefixing(self, sql: str) -> str:
        """Fix issues with schema prefixing."""
        # Remove incorrect double prefixing like dbo.WIMS_AT.
        if self.schema_prefix:
            # Remove patterns like dbo.WIMS_AT. and replace with just dbo.
            sql = re.sub(rf'{re.escape(self.schema_prefix)}\.[A-Za-z_][A-Za-z0-9_]*\.', f'{self.schema_prefix}.', sql)
        return sql

    def _convert_decode_to_case(self, sql: str) -> str:
        """Convert Oracle DECODE function to SQL Server CASE statement."""
        
        # Handle the specific complex nested DECODE case in Task-DC.sql
        # This pattern: DECODE(section_count.NO_OF_SECTIONS, 2, DECODE(st.ID, 1, 'Tubing', st.Description), st.DESCRIPTION)
        def complex_decode_replacer(match):
            outer_expr = match.group(1).strip()  # section_count.NO_OF_SECTIONS
            outer_value = match.group(2).strip()  # 2
            inner_decode = match.group(3).strip()  # DECODE(st.ID, 1, 'Tubing', st.Description)
            else_expr = match.group(4).strip()     # st.DESCRIPTION
            
            # Process the inner DECODE
            if inner_decode.upper().startswith('DECODE('):
                # Extract inner DECODE parameters
                inner_params = inner_decode[7:-1]  # Remove DECODE( and )
                inner_parts = []
                current_part = ""
                paren_count = 0
                
                for char in inner_params:
                    if char == '(':
                        paren_count += 1
                        current_part += char
                    elif char == ')':
                        paren_count -= 1
                        current_part += char
                    elif char == ',' and paren_count == 0:
                        inner_parts.append(current_part.strip())
                        current_part = ""
                    else:
                        current_part += char
                
                if current_part:
                    inner_parts.append(current_part.strip())
                
                if len(inner_parts) >= 3:
                    # Build inner CASE
                    inner_case = f"CASE WHEN {inner_parts[0]} = {inner_parts[1]} THEN {inner_parts[2]}"
                    if len(inner_parts) >= 4:
                        inner_case += f" ELSE {inner_parts[3]}"
                    inner_case += " END"
                    
                    # Build outer CASE
                    result = f"CASE WHEN {outer_expr} = {outer_value} THEN {inner_case} ELSE {else_expr} END"
                    return result
            
            # If we can't parse it properly, return original
            return match.group(0)
        
        # Pattern for the complex nested DECODE in Task-DC.sql
        sql = re.sub(
            r'DECODE\s*\(\s*([^,]+)\s*,\s*([^,]+)\s*,\s*(DECODE\s*\(.*?\))\s*,\s*([^)]+)\s*\)',
            complex_decode_replacer,
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle simple DECODE functions
        def decode_replacer(match):
            args = match.group(1)
            # Split args by comma but respect nested parentheses
            arg_list = []
            current_arg = ""
            paren_count = 0
            
            for char in args:
                if char == '(':
                    paren_count += 1
                    current_arg += char
                elif char == ')':
                    paren_count -= 1
                    current_arg += char
                elif char == ',' and paren_count == 0:
                    arg_list.append(current_arg.strip())
                    current_arg = ""
                else:
                    current_arg += char
            
            if current_arg:
                arg_list.append(current_arg.strip())
            
            if len(arg_list) >= 3:
                # Convert to CASE statement
                case_expr = "CASE " + arg_list[0]
                i = 1
                while i < len(arg_list) - 1:
                    case_expr += f" WHEN {arg_list[i]} THEN {arg_list[i+1]}"
                    i += 2
                
                # Handle ELSE part if exists
                if i < len(arg_list):
                    case_expr += f" ELSE {arg_list[i]}"
                
                case_expr += " END"
                return case_expr
            else:
                # If we can't parse it properly, leave it as is for now
                return match.group(0)
        
        # Pattern to match DECODE(...)
        sql = re.sub(r'\bDECODE\s*\(([^)]*(?:\([^)]*\)[^)]*)*)\)', decode_replacer, sql, flags=re.IGNORECASE)
        
        return sql

    def _convert_create_or_replace(self, sql: str) -> str:
        """Convert CREATE OR REPLACE to appropriate SQL Server syntax."""
        # Remove any existing DROP VIEW statements to avoid duplicates
        sql = re.sub(r'^\s*drop\s+view\s+[^\n;]+;?\s*', '', sql, flags=re.IGNORECASE | re.MULTILINE)
        
        # For views, we need to DROP VIEW first if it exists, then CREATE VIEW
        # Fix the regex to properly extract the view name
        def replace_create_or_replace(match):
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
            # SQL Server uses DROP VIEW IF EXISTS (SQL Server 2016+) or the older method
            drop_statement = f"IF OBJECT_ID('{clean_view_name}', 'V') IS NOT NULL\n    DROP VIEW {clean_view_name};"
            # Convert CREATE OR REPLACE to just CREATE
            create_statement = f"CREATE VIEW {full_view_name}"
            
            return f"{drop_statement}\nGO\n{create_statement}"
        
        # Fixed regex pattern to properly match quoted identifiers and schema prefixes
        sql = re.sub(
            r'(CREATE\s+OR\s+REPLACE\s+(?:EDITIONABLE\s+)?VIEW)\s+((?:[a-zA-Z_][a-zA-Z0-9_]*\.)?(?:\"[^\"]+\"|[a-zA-Z_][a-zA-Z0-9_]*))',
            replace_create_or_replace,
            sql,
            flags=re.IGNORECASE
        )
        return sql

    def _convert_oracle_datatypes(self, sql: str) -> str:
        """Convert Oracle data types to SQL Server equivalents."""
        # Convert NUMBER to appropriate SQL Server types
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*,\s*0\s*\)', r'INT', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*\)', r'INT', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)', r'DECIMAL(\1,\2)', sql, flags=re.IGNORECASE)
        sql = re.sub(r'\bNUMBER\b', r'INT', sql, flags=re.IGNORECASE)
        
        # Convert NVARCHAR2 to NVARCHAR
        sql = re.sub(r'\bNVARCHAR2\b', 'NVARCHAR', sql, flags=re.IGNORECASE)
        
        # Convert VARCHAR2 to VARCHAR
        sql = re.sub(r'\bVARCHAR2\b', 'VARCHAR', sql, flags=re.IGNORECASE)
        
        return sql

    def _convert_comment_syntax(self, sql: str) -> str:
        """Convert Oracle COMMENT ON syntax to SQL Server equivalent."""
        # Convert COMMENT ON COLUMN table.column IS 'comment' to SQL Server equivalent
        # SQL Server uses extended properties for comments
        def replace_comment(match):
            table_name = match.group(1)
            column_name = match.group(2)
            comment = match.group(3)
            # Remove schema prefix from table name if present
            clean_table_name = table_name.split('.')[-1] if '.' in table_name else table_name
            return f"EXEC sp_addextendedproperty @name = N'MS_Description', @value = N{comment}, @level0type = N'SCHEMA', @level0name = '{self.schema_prefix or 'dbo'}', @level1type = N'TABLE', @level1name = N'{clean_table_name}', @level2type = N'COLUMN', @level2name = N'{column_name}';\nGO"
        
        sql = re.sub(
            r'COMMENT\s+ON\s+COLUMN\s+([a-zA-Z_][a-zA-Z0-9_.]*)\.([a-zA-Z_][a-zA-Z0-9_]*)\s+IS\s+(\'[^\']*\')\s*;',
            replace_comment,
            sql,
            flags=re.IGNORECASE
        )
        return sql

    def _add_schema_prefix_to_create_statements(self, sql: str) -> str:
        """Add schema prefix to CREATE statements."""
        # Replace CREATE statements with schema prefix
        # Match CREATE followed by optional OR REPLACE, then object type and a name that doesn't contain a dot
        # Handle both quoted and unquoted identifiers
        def replace_create(match):
            prefix = match.group(1)
            obj_name = match.group(2)
            # Only add schema prefix if the object name doesn't already contain a dot (i.e., not already prefixed)
            if '.' not in obj_name:
                # Handle quoted identifiers
                if obj_name.startswith('"') and obj_name.endswith('"'):
                    return f'{prefix}{self.schema_prefix}.{obj_name}'
                else:
                    return f'{prefix}{self.schema_prefix}.{obj_name}'
            # If it already has a schema prefix, replace it with our schema prefix
            parts = obj_name.split('.')
            if len(parts) > 1:
                # Replace the first part (schema) with our schema prefix
                parts[0] = self.schema_prefix
                return f'{prefix}{".".join(parts)}'
            return match.group(0)
        
        sql = re.sub(
            r'(CREATE(?:\s+OR\s+REPLACE)?\s+(?:EDITIONABLE\s+)?(?:PROCEDURE|FUNCTION|PACKAGE|TRIGGER|VIEW|TABLE)\s+)((?:[a-zA-Z_][a-zA-Z0-9_]*\.)?(?:\"[^\"]+\"|[a-zA-Z_][a-zA-Z0-9_]*))',
            replace_create,
            sql,
            flags=re.IGNORECASE
        )
        return sql

    def _add_schema_prefix_to_references(self, sql: str) -> str:
        """Add schema prefix to object references in SQL statements."""
        if not self.schema_prefix:
            return sql
            
        # Handle comma-separated table lists in FROM clauses more comprehensively
        def replace_from_clause(match):
            full_match = match.group(0)
            # Extract the part after FROM
            from_part = full_match[len(match.group(1)):]
            
            # Split by comma, but be careful about nested queries
            # This is a simplified approach - a full SQL parser would be better
            tables = []
            current = ""
            paren_count = 0
            
            for char in from_part:
                if char == '(':
                    paren_count += 1
                    current += char
                elif char == ')':
                    paren_count -= 1
                    current += char
                elif char == ',' and paren_count == 0:
                    tables.append(current.strip())
                    current = ""
                else:
                    current += char
                    
            if current:
                tables.append(current.strip())
                
            # Process each table/reference
            processed_tables = []
            for table in tables:
                # Skip subqueries and complex expressions
                if '(' in table or 'SELECT' in table.upper():
                    processed_tables.append(table)
                    continue
                    
                # Handle simple table references with optional aliases
                # Split on whitespace to separate table from alias
                parts = table.split()
                if parts:
                    table_name = parts[0]
                    # Check if it's already prefixed
                    if not table_name.startswith(f'{self.schema_prefix}.'):
                        # Check if it's a valid identifier (not already schema-prefixed)
                        if '.' not in table_name and (
                           re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', table_name) or 
                           (table_name.startswith('"') and table_name.endswith('"'))):
                            parts[0] = f'{self.schema_prefix}.{table_name}'
                        elif '.' in table_name:
                            # Replace existing schema prefix with our schema prefix
                            name_parts = table_name.split('.')
                            if len(name_parts) > 1:
                                name_parts[0] = self.schema_prefix
                                parts[0] = '.'.join(name_parts)
                    processed_tables.append(' '.join(parts))
                else:
                    processed_tables.append(table)
                    
            return match.group(1) + ', '.join(processed_tables)
        
        # Handle FROM clauses
        sql = re.sub(
            r'(\bFROM\s+)([^;\n]*?)(?=[;\n]|$)',
            replace_from_clause,
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle JOIN clauses
        sql = re.sub(
            rf'(\bJOIN\s+)(?![{re.escape(self.schema_prefix)}]\.)([a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\"|\w+\.[a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\")',
            rf'\1{self.schema_prefix}.\2',
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle UPDATE statements
        sql = re.sub(
            rf'(\bUPDATE\s+)(?![{re.escape(self.schema_prefix)}]\.)([a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\"|\w+\.[a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\")',
            rf'\1{self.schema_prefix}.\2',
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle INSERT INTO statements
        sql = re.sub(
            rf'(\bINSERT\s+INTO\s+)(?![{re.escape(self.schema_prefix)}]\.)([a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\"|\w+\.[a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\")',
            rf'\1{self.schema_prefix}.\2',
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle DELETE FROM statements
        sql = re.sub(
            rf'(\bDELETE\s+FROM\s+)(?![{re.escape(self.schema_prefix)}]\.)([a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\"|\w+\.[a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\")',
            rf'\1{self.schema_prefix}.\2',
            sql,
            flags=re.IGNORECASE
        )
        
        # Handle ALTER TABLE statements
        sql = re.sub(
            rf'(\bALTER\s+TABLE\s+)(?![{re.escape(self.schema_prefix)}]\.)([a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\"|\w+\.[a-zA-Z_][a-zA-Z0-9_]*|\"[a-zA-Z_][a-zA-Z0-9_]*\")',
            rf'\1{self.schema_prefix}.\2',
            sql,
            flags=re.IGNORECASE
        )
            
        return sql