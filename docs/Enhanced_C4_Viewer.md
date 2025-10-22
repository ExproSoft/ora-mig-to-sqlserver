# 🏗️ Oracle to SQL Server Conversion Toolkit - C4 Architecture
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


<div align="center">
  
  ![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
  ![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
  ![Architecture](https://img.shields.io/badge/Architecture-C4-orange?style=for-the-badge)
  
</div>

Welcome to the architectural documentation for the Oracle to SQL Server Conversion Toolkit. This document provides a comprehensive view of the system using the C4 model, which helps visualize the architecture at different levels of abstraction.

---

## 📋 Table of Contents

- [System Context](#-system-context)
- [Container View](#-container-view)
- [Component View](#-component-view)
- [Deployment View](#-deployment-view)
- [Key Components](#-key-components)
- [Architecture Decisions](#-key-architectural-decisions)
- [Quality Attributes](#-quality-attributes)

---

## 🌐 System Context

The system context diagram shows the Oracle to SQL Server Conversion Toolkit and its relationship with external entities.

### Purpose
The toolkit assists with migrating Oracle database artifacts (DDL, DML, PL/SQL) into deployable SQL Server artifacts with automated conversion capabilities.

### Scope
- Converting Oracle SQL artifacts to SQL Server equivalents
- Mapping Oracle data types to SQL Server data types
- Translating Oracle-specific functions to SQL Server equivalents
- Providing extensibility through a plugin architecture
- Generating validation reports and confidence scores

![Diagram](diagrams/Enhanced_C4_Viewer_diagram_1.png)

### Key System Dependencies
| Dependency | Description |
|------------|-------------|
| **Oracle Database Artifacts** | Source artifacts that need to be converted |
| **SQL Server Database** | Target environment for converted artifacts |
| **Plugin Repository** | Extension modules for custom conversion rules |
| **Configuration Files** | JSON files controlling conversion behavior |

---

## 📦 Container View

The container diagram breaks down the system into its main technical building blocks.

![Diagram](diagrams/Enhanced_C4_Viewer_diagram_2.png)

### Container Descriptions

<details>
<summary>🔍 CLI Interface <code>[Python argparse]</code></summary>

**Responsibilities**: 
- Parse command-line arguments
- Orchestrate the conversion process
- Handle input/output file operations
- Provide user feedback
</details>

<details>
<summary>⚙️ Conversion Engine <code>[Python]</code></summary>

**Responsibilities**:
- Coordinate the conversion process
- Load and manage plugins
- Execute validation pipeline
- Generate conversion results
</details>

<details>
<summary>🔄 Artifact Converter <code>[Python + Regex]</code></summary>

**Responsibilities**:
- Convert Oracle views to SQL Server views
- Convert Oracle procedures to SQL Server procedures
- Apply schema prefixing
- Handle Oracle-specific syntax conversions
</details>

<details>
<summary>🔢 Data Type Mapper <code>[Python]</code></summary>

**Responsibilities**:
- Map Oracle data types to SQL Server equivalents
- Apply conditional mapping rules
- Generate diagnostics for unmapped types
</details>

<details>
<summary>🧮 Function Catalog <code>[Python]</code></summary>

**Responsibilities**:
- Translate Oracle functions to SQL Server equivalents
- Handle function-specific conversion logic
- Generate diagnostics for unsupported functions
</details>

<details>
<summary>✅ Validation Pipeline <code>[Python]</code></summary>

**Responsibilities**:
- Execute validation rules on converted artifacts
- Calculate confidence scores
- Generate diagnostic reports
</details>

<details>
<summary>🔌 Plugin Loader <code>[Python importlib]</code></summary>

**Responsibilities**:
- Discover and load plugin modules
- Register plugin components with the system
- Manage plugin lifecycle
</details>

<details>
<summary>⚙️ Configuration Loader <code>[Python JSON]</code></summary>

**Responsibilities**:
- Load configuration from JSON files
- Merge configuration layers
- Provide configuration access to other components
</details>

<details>
<summary>📝 Logging System <code>[Python JSON logging]</code></summary>

**Responsibilities**:
- Generate structured log entries
- Provide logging utilities for all components
- Support different log levels and contexts
</details>

---

## 🔧 Component View

The component diagram provides a detailed view of the Conversion Engine container.

![Diagram](diagrams/Enhanced_C4_Viewer_diagram_3.png)

### Component Descriptions

<details>
<summary>🧩 ConversionEngine</summary>

Main entry point for the conversion process that:
- Initializes all core components
- Loads plugins and registers their extensions
- Orchestrates artifact conversion
- Executes validation pipeline
- Generates conversion results
</details>

<details>
<summary>🔄 ArtifactConverter</summary>

Converts individual Oracle artifacts with:
- Schema prefixing for created objects
- Schema prefixing for object references
- Coordination of detailed conversion process
</details>

<details>
<summary>🔢 DataTypeMapper</summary>

Manages data type mapping rules:
- Registry of data type mapping rules
- Resolution of Oracle data types to SQL Server equivalents
- Conditional mapping based on metadata
- Diagnostic generation for mapping issues
</details>

<details>
<summary>🧮 FunctionCatalog</summary>

Manages function translations:
- Registry of function translations
- Translation of Oracle functions to SQL Server equivalents
- Function-specific conversion logic
- Diagnostic generation for unsupported functions
</details>

---

## ☁️ Deployment View

The deployment diagram shows how the system is deployed across different environments.

![Diagram](diagrams/Enhanced_C4_Viewer_diagram_4.png)

---

## 🚀 Key Components

### Core Conversion Pipeline
![Diagram](diagrams/Enhanced_C4_Viewer_diagram_5.png)

### Extensibility Features
- **Plugin Architecture** → Custom data type mappings
- **Configuration System** → Environment-specific settings
- **Validation Framework** → Quality assurance checks

### Technology Stack
| Layer | Technology |
|-------|------------|
| **Language** | Python 3.11+ |
| **Packaging** | setuptools |
| **Testing** | pytest |
| **Documentation** | Markdown + Mermaid |
| **Configuration** | JSON |

---

## 🎯 Key Architectural Decisions

### 1. Plugin Architecture
The toolkit uses a plugin architecture to allow for extensibility without modifying core code:
- Custom data type mappings
- Organization-specific function translations
- Additional validation rules

### 2. Hierarchical Configuration
Configuration is managed through a hierarchical system:
- Default settings
- Environment-specific overrides
- Runtime parameter customization

### 3. Structured Logging
All logs are generated in structured JSON format:
- Easy parsing and analysis
- Better troubleshooting capabilities
- Integration with monitoring systems

### 4. Diagnostic-Driven Approach
The system generates detailed diagnostics for:
- Unmapped data types
- Unsupported functions
- Conversion issues
- Confidence scoring

---

## 🏆 Quality Attributes

| Attribute | Description |
|----------|-------------|
| **Modularity** | Clear separation of concerns between components |
| **Testability** | Components designed for unit testing |
| **Maintainability** | Clean code organization and comprehensive documentation |
| **Performance** | Efficient processing of SQL artifacts |
| **Security** | Local file processing with no external data transmission |
| **Usability** | Simple command-line interface with clear diagnostic messages |

---

## 📚 Additional Documentation

For more detailed information, please refer to:
- [C4_Context.md](C4_Context.md) - Detailed context diagram
- [C4_Container.md](C4_Container.md) - Detailed container diagram
- [C4_Component.md](C4_Component.md) - Detailed component diagram
- [C4_Deployment.md](C4_Deployment.md) - Detailed deployment diagram

---

<div align="center">
  
  🏗️ *This documentation was automatically generated to provide a beautiful, interactive view of the Oracle to SQL Server Conversion Toolkit architecture using the C4 model.*
  
</div>