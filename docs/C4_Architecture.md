# C4 Architecture Documentation - Oracle to SQL Server Conversion Toolkit
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


## Overview

This document provides a comprehensive architectural overview of the Oracle to SQL Server Conversion Toolkit using the C4 model. The C4 model consists of four levels of abstraction:

1. **Context** - System landscape and relationships with external entities
2. **Containers** - High-level technical building blocks and their relationships
3. **Components** - Detailed decomposition of containers
4. **Code** - Implementation details (not covered in this document)

## Table of Contents

1. [Context Diagram](#context-diagram)
2. [Container Diagram](#container-diagram)
3. [Component Diagram](#component-diagram)
4. [Deployment Diagram](#deployment-diagram)
5. [Key Architectural Decisions](#key-architectural-decisions)
6. [Quality Attributes](#quality-attributes)

## Context Diagram

The context diagram shows the system as a single box and its relationships with external entities.

![Context Diagram](C4_Context.md)

Key points:
- The toolkit is used by Database Administrators, DevOps Engineers, and Development Teams
- It converts Oracle database artifacts to SQL Server artifacts
- It supports plugin extensions and configuration files

## Container Diagram

The container diagram breaks down the system into its main technical components.

![Container Diagram](C4_Container.md)

Key containers:
- **CLI Interface**: Command-line interface for user interaction
- **Conversion Engine**: Core engine that orchestrates the conversion process
- **Artifact Converter**: Handles conversion of specific artifact types
- **Data Type Mapper**: Maps Oracle data types to SQL Server equivalents
- **Function Catalog**: Translates Oracle functions to SQL Server equivalents
- **Validation Pipeline**: Validates converted artifacts and calculates confidence scores
- **Plugin Loader**: Loads and manages plugin extensions
- **Configuration Loader**: Manages configuration settings
- **Logging System**: Provides structured logging capabilities

## Component Diagram

The component diagram provides a detailed view of the Conversion Engine container.

![Component Diagram](C4_Component.md)

Key components:
- **ConversionEngine**: Main entry point that coordinates all conversion activities
- **ArtifactConverter**: Converts individual artifacts with various helper functions
- **DataTypeMapper**: Manages data type mapping rules
- **FunctionCatalog**: Manages function translation rules
- **ValidationPipeline**: Executes validation rules and calculates confidence scores
- **PluginLoader**: Discovers and loads plugin modules
- **ConfigLoader**: Loads and merges configuration files
- **JsonLogger**: Provides structured logging capabilities

## Deployment Diagram

The deployment diagram shows how the system is deployed across different environments.

![Deployment Diagram](C4_Deployment.md)

Key deployment considerations:
- Development environment for building and testing
- Production environment for executing conversions
- External systems for input artifacts and output deployment

## Key Architectural Decisions

### 1. Plugin Architecture
The toolkit uses a plugin architecture to allow for extensibility without modifying core code. This enables:
- Custom data type mappings
- Organization-specific function translations
- Additional validation rules

### 2. Hierarchical Configuration
Configuration is managed through a hierarchical system that allows:
- Default settings
- Environment-specific overrides
- Runtime parameter customization

### 3. Structured Logging
All logs are generated in structured JSON format to enable:
- Easy parsing and analysis
- Better troubleshooting capabilities
- Integration with monitoring systems

### 4. Diagnostic-Driven Approach
The system generates detailed diagnostics for:
- Unmapped data types
- Unsupported functions
- Conversion issues
- Confidence scoring

## Quality Attributes

### 1. Modularity
- Clear separation of concerns between components
- Well-defined interfaces between modules
- Plugin architecture for extensibility

### 2. Testability
- Components designed for unit testing
- Automated test suite covering core functionality
- Mockable interfaces for testing

### 3. Maintainability
- Clean code organization
- Comprehensive documentation
- Consistent coding standards

### 4. Performance
- Efficient processing of SQL artifacts
- Memory-conscious design
- Parallel processing capabilities

### 5. Security
- Local file processing (no external data transmission)
- Secure configuration management
- Audit logging capabilities

### 6. Usability
- Simple command-line interface
- Clear diagnostic messages
- Comprehensive documentation

## Conclusion

The Oracle to SQL Server Conversion Toolkit is designed as a modular, extensible system that can be easily adapted to different organizational needs. The architecture supports both simple conversions and complex enterprise scenarios through its plugin system and configuration management.