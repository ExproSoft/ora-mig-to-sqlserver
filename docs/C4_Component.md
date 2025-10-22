# C4 Component Diagram - Oracle to SQL Server Conversion Toolkit
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


## Overview

This document provides a detailed view of the components within the Conversion Engine container and their relationships.

## Component View

![Diagram](diagrams/C4_Component_diagram_1.png)

## Component Descriptions

### ConversionEngine
- **Responsibilities**:
  - Main entry point for the conversion process
  - Initializes all core components
  - Loads plugins and registers their extensions
  - Orchestrates artifact conversion
  - Executes validation pipeline
  - Generates conversion results

### ArtifactConverter
- **Responsibilities**:
  - Converts individual Oracle artifacts (views and procedures)
  - Applies schema prefixing to created objects
  - Applies schema prefixing to object references
  - Coordinates the detailed conversion process

### DataTypeMapper
- **Responsibilities**:
  - Maintains registry of data type mapping rules
  - Resolves Oracle data types to SQL Server equivalents
  - Applies conditional mapping based on metadata
  - Generates diagnostics for mapping issues

### FunctionCatalog
- **Responsibilities**:
  - Maintains registry of function translations
  - Translates Oracle functions to SQL Server equivalents
  - Handles function-specific conversion logic
  - Generates diagnostics for unsupported functions

### ValidationPipeline
- **Responsibilities**:
  - Manages a chain of validation functions
  - Executes validation rules on converted artifacts
  - Aggregates diagnostic information
  - Calculates confidence scores

### PluginLoader
- **Responsibilities**:
  - Discovers and loads plugin modules
  - Instantiates plugin components
  - Registers plugin extensions with core components
  - Handles plugin loading errors

### ConfigLoader
- **Responsibilities**:
  - Loads configuration from JSON files
  - Merges multiple configuration layers
  - Provides access to configuration settings
  - Handles configuration validation

### JsonLogger
- **Responsibilities**:
  - Generates structured JSON log entries
  - Supports different log levels (info, warning, error)
  - Provides contextual information in logs
  - Handles diagnostic information logging

### _convert_oracle_to_sqlserver
- **Responsibilities**:
  - Main conversion function that orchestrates all Oracle to SQL Server transformations
  - Applies various conversion rules in sequence
  - Handles the bulk of syntax transformations

### Specific Conversion Functions
- **_convert_decode_to_case**: Converts Oracle DECODE functions to SQL Server CASE statements
- **_convert_create_or_replace**: Converts Oracle CREATE OR REPLACE syntax to SQL Server equivalents
- **_convert_oracle_datatypes**: Maps Oracle data types to SQL Server data types
- **_convert_comment_syntax**: Converts Oracle COMMENT ON syntax to SQL Server extended properties
- **_convert_oracle_keep_syntax**: Handles Oracle KEEP (DENSE_RANK ...) syntax
- **_convert_oracle_outer_join**: Converts Oracle outer join syntax (+) to SQL Server LEFT JOIN
- **_convert_oracle_keywords**: Converts Oracle-specific keywords to SQL Server equivalents
- **_fix_table_creation**: Fixes Oracle-specific table creation syntax
- **_fix_insert_statements**: Fixes INSERT statements with quoted identifiers
- **_fix_schema_prefixing**: Fixes issues with schema prefixing

### Validation Functions
- **syntax_validator**: Checks that artifacts contain CREATE statements
- **confidence_score**: Calculates confidence score based on diagnostics

### Data Structures
- **MappingRule**: Represents a single data type mapping rule
- **Translation**: Represents a function translation rule