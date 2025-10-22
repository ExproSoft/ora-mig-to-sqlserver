# Key Components Visualization
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


This document provides a visual overview of the key components in the Oracle to SQL Server Conversion Toolkit.

```mermaid
graph TD
    A[User] --> B[CLI Interface]
    B --> C[Conversion Engine]
    C --> D[Configuration Loader]
    C --> E[Plugin Loader]
    C --> F[Artifact Converter]
    C --> G[Data Type Mapper]
    C --> H[Function Catalog]
    C --> I[Validation Pipeline]
    C --> J[Logging System]
    
    E --> K[Plugin Modules]
    F --> L[Conversion Logic]
    G --> M[Mapping Rules]
    H --> N[Function Translations]
    I --> O[Validators]
    
    style A fill:#FFE4C4,stroke:#333
    style B fill:#98FB98,stroke:#333
    style C fill:#FFB6C1,stroke:#333
    style D fill:#87CEEB,stroke:#333
    style E fill:#87CEEB,stroke:#333
    style F fill:#87CEEB,stroke:#333
    style G fill:#87CEEB,stroke:#333
    style H fill:#87CEEB,stroke:#333
    style I fill:#87CEEB,stroke:#333
    style J fill:#87CEEB,stroke:#333
    style K fill:#DDA0DD,stroke:#333
    style L fill:#DDA0DD,stroke:#333
    style M fill:#DDA0DD,stroke:#333
    style N fill:#DDA0DD,stroke:#333
    style O fill:#DDA0DD,stroke:#333
```

## Component Relationships

### Core Flow
1. **User** interacts with the **CLI Interface**
2. **CLI Interface** initializes the **Conversion Engine**
3. **Conversion Engine** loads configuration via **Configuration Loader**
4. **Conversion Engine** loads plugins via **Plugin Loader**
5. **Conversion Engine** processes artifacts through **Artifact Converter**
6. **Artifact Converter** uses **Data Type Mapper** and **Function Catalog** for conversions
7. **Conversion Engine** validates results through **Validation Pipeline**
8. **Conversion Engine** logs activities through **Logging System**

### Extension Points
- **Plugin Modules** can extend:
  - Data type mappings via **Mapping Rules**
  - Function translations via **Function Translations**
  - Validation rules via **Validators**

### Data Flow
- Configuration data flows from **Configuration Loader** to all components
- Plugin extensions flow from **Plugin Loader** to respective components
- Artifact data flows through **Artifact Converter** with transformations
- Diagnostic data flows through **Validation Pipeline** to **Logging System**
- Results flow back to **CLI Interface** for output

## Component Responsibilities

### CLI Interface
- Parse command-line arguments
- Orchestrate conversion process
- Handle input/output operations
- Provide user feedback

### Conversion Engine
- Coordinate all conversion activities
- Manage component lifecycle
- Execute validation pipeline
- Generate final results

### Configuration Loader
- Load and merge configuration files
- Provide configuration access
- Handle configuration validation

### Plugin Loader
- Discover plugin modules
- Load plugin components
- Register plugin extensions
- Manage plugin lifecycle

### Artifact Converter
- Convert Oracle artifacts to SQL Server equivalents
- Apply schema prefixing
- Handle syntax transformations
- Coordinate detailed conversion logic

### Data Type Mapper
- Maintain data type mapping rules
- Resolve Oracle types to SQL Server types
- Generate mapping diagnostics

### Function Catalog
- Maintain function translations
- Translate Oracle functions to SQL Server equivalents
- Generate translation diagnostics

### Validation Pipeline
- Execute validation rules
- Calculate confidence scores
- Generate validation diagnostics

### Logging System
- Generate structured logs
- Provide logging utilities
- Handle diagnostic information