# C4 Container Diagram - Oracle to SQL Server Conversion Toolkit
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


## Overview

The Oracle to SQL Server Conversion Toolkit is a standalone Python application that consists of several key components working together to provide automated conversion capabilities from Oracle to SQL Server database artifacts.

## Container View

![Diagram](diagrams/C4_Container_diagram_1.png)

## Container Descriptions

### CLI Interface
- **Technology**: Python argparse
- **Responsibilities**: 
  - Parse command-line arguments
  - Orchestrate the conversion process
  - Handle input/output file operations
  - Provide user feedback

### Conversion Engine
- **Technology**: Python
- **Responsibilities**:
  - Coordinate the conversion process
  - Load and manage plugins
  - Execute validation pipeline
  - Generate conversion results

### Artifact Converter
- **Technology**: Python with regular expressions
- **Responsibilities**:
  - Convert Oracle views to SQL Server views
  - Convert Oracle procedures to SQL Server procedures
  - Apply schema prefixing
  - Handle Oracle-specific syntax conversions

### Data Type Mapper
- **Technology**: Python
- **Responsibilities**:
  - Map Oracle data types to SQL Server equivalents
  - Apply conditional mapping rules
  - Generate diagnostics for unmapped types

### Function Catalog
- **Technology**: Python
- **Responsibilities**:
  - Translate Oracle functions to SQL Server equivalents
  - Handle function-specific conversion logic
  - Generate diagnostics for unsupported functions

### Validation Pipeline
- **Technology**: Python
- **Responsibilities**:
  - Execute validation rules on converted artifacts
  - Calculate confidence scores
  - Generate diagnostic reports

### Plugin Loader
- **Technology**: Python importlib
- **Responsibilities**:
  - Discover and load plugin modules
  - Register plugin components with the system
  - Manage plugin lifecycle

### Configuration Loader
- **Technology**: Python JSON
- **Responsibilities**:
  - Load configuration from JSON files
  - Merge configuration layers
  - Provide configuration access to other components

### Logging System
- **Technology**: Python JSON logging
- **Responsibilities**:
  - Generate structured log entries
  - Provide logging utilities for all components
  - Support different log levels and contexts

### Plugin Modules
- **Technology**: Python modules
- **Responsibilities**:
  - Extend data type mappings
  - Provide custom function translations
  - Add validation rules
  - Implement organization-specific conversion logic

### Configuration Files
- **Technology**: JSON
- **Responsibilities**:
  - Store conversion settings
  - Define environment-specific configurations
  - Control feature flags and plugin loading

### Validators
- **Technology**: Python validation functions
- **Responsibilities**:
  - Validate converted artifacts
  - Check syntax and semantic correctness
  - Generate diagnostic information