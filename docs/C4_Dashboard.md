<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>

# 🏗️ Oracle to SQL Server Conversion Toolkit - C4 Architecture Dashboard

<div align="center">
  
  ![Python](https://img.shields.io/badge/Python-3.11+-blue?style=for-the-badge&logo=python)
  ![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
  ![Architecture](https://img.shields.io/badge/Architecture-C4-orange?style=for-the-badge)
  
</div>

---

## 🎯 Overview

The Oracle to SQL Server Conversion Toolkit is a sophisticated software solution designed to automate the migration of Oracle database artifacts to Microsoft SQL Server. This dashboard provides a comprehensive view of the system architecture using the C4 model.

---

## 📊 System Dashboard

### 📈 Key Metrics
| Metric | Value |
|--------|-------|
| **Components** | 12 Core Modules |
| **Plugins** | Extensible Architecture |
| **Languages** | Python 3.11+ |
| **Validation** | Built-in Pipeline |
| **Confidence Scoring** | Automated |

### 🎨 System Characteristics
- **Technology**: Python 3.11+
- **Extensibility**: Plugin-based architecture
- **Validation**: Built-in validation pipeline with confidence scoring
- **Configuration**: Hierarchical JSON-based configuration system
- **Output**: Converted SQL artifacts and machine-readable scorecards

---

## 🌐 Level 1: System Context

The system context diagram shows the Oracle to SQL Server Conversion Toolkit and its relationship with external entities.

<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_1.png" alt="System Context Diagram">
</div>

### 👥 Users & External Systems
| Entity | Role |
|--------|------|
| **Database Administrator** | Primary user of the toolkit |
| **DevOps Engineer** | Integrates toolkit into CI/CD pipelines |
| **Development Team** | Reviews and validates converted artifacts |
| **Oracle Database Artifacts** | Source of migration |
| **SQL Server Database** | Target deployment environment |
| **Plugin Repository** | Extension modules |
| **Configuration Files** | Settings and preferences |

---

## 📦 Level 2: Container View

The container diagram breaks down the system into its main technical building blocks.

<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_2.png" alt="Container View Diagram">
</div>

### 🧱 Core Containers
<details>
<summary>🔍 CLI Interface <code>[User Interface]</code></summary>

**Technology**: Python argparse  
**Responsibilities**: 
- Parse command-line arguments
- Orchestrate the conversion process
- Handle input/output file operations
- Provide user feedback
</details>

<details>
<summary>⚙️ Conversion Engine <code>[Core Engine]</code></summary>

**Technology**: Python  
**Responsibilities**:
- Coordinate the conversion process
- Load and manage plugins
- Execute validation pipeline
- Generate conversion results
</details>

<details>
<summary>🔄 Artifact Converter <code>[Transformation]</code></summary>

**Technology**: Python + Regex  
**Responsibilities**:
- Convert Oracle views to SQL Server views
- Convert Oracle procedures to SQL Server procedures
- Apply schema prefixing
- Handle Oracle-specific syntax conversions
</details>

<details>
<summary>🔢 Data Type Mapper <code>[Mapping]</code></summary>

**Technology**: Python  
**Responsibilities**:
- Map Oracle data types to SQL Server equivalents
- Apply conditional mapping rules
- Generate diagnostics for unmapped types
</details>

<details>
<summary>🧮 Function Catalog <code>[Translation]</code></summary>

**Technology**: Python  
**Responsibilities**:
- Translate Oracle functions to SQL Server equivalents
- Handle function-specific conversion logic
- Generate diagnostics for unsupported functions
</details>

<details>
<summary>✅ Validation Pipeline <code>[Quality Assurance]</code></summary>

**Technology**: Python  
**Responsibilities**:
- Execute validation rules on converted artifacts
- Calculate confidence scores
- Generate diagnostic reports
</details>

---

## 🔧 Level 3: Component View

The component diagram provides a detailed view of the Conversion Engine container.

<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_3.png" alt="Component View Diagram">
</div>

### 🧩 Key Components

#### Conversion Engine Components
| Component | Description |
|-----------|-------------|
| **ConversionEngine** | Main entry point coordinating all activities |
| **ArtifactConverter** | Handles artifact-specific conversions |
| **DataTypeMapper** | Manages data type mappings |
| **FunctionCatalog** | Manages function translations |
| **ValidationPipeline** | Ensures quality of output |
| **PluginLoader** | Loads extension modules |
| **ConfigLoader** | Manages configuration |
| **JsonLogger** | Provides structured logging |

#### Artifact Converter Subcomponents
| Subcomponent | Function |
|--------------|----------|
| **_convert_oracle_to_sqlserver** | Main conversion orchestrator |
| **_convert_decode_to_case** | Converts DECODE to CASE |
| **_convert_create_or_replace** | Handles CREATE OR REPLACE |
| **_convert_oracle_datatypes** | Maps data types |
| **_convert_comment_syntax** | Converts comments |
| **_add_schema_prefix** | Adds schema prefixes |

---

## ☁️ Level 4: Deployment View

The deployment diagram shows how the system is deployed across different environments.

<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_4.png" alt="Deployment View Diagram">
</div>

### 🚀 Deployment Scenarios

#### Development Deployment
- **Environment**: Local developer workstation
- **Requirements**: Python 3.11+, Git
- **Purpose**: Development and testing

#### Production Deployment
- **Environment**: Build server and target deployment
- **Requirements**: Python 3.11+, CI/CD integration
- **Purpose**: Automated conversion pipelines

---

## 🏆 Quality Attributes

### 📊 Quality Attribute Ratings
| Attribute | Rating | Notes |
|----------|--------|-------|
| **Modularity** | ⭐⭐⭐⭐⭐ | Clear separation of concerns |
| **Testability** | ⭐⭐⭐⭐⭐ | Comprehensive test suite |
| **Maintainability** | ⭐⭐⭐⭐⭐ | Clean documentation and code |
| **Performance** | ⭐⭐⭐⭐☆ | Efficient for typical workloads |
| **Security** | ⭐⭐⭐⭐⭐ | Local processing, no external data |
| **Usability** | ⭐⭐⭐⭐☆ | Simple CLI interface |
| **Extensibility** | ⭐⭐⭐⭐⭐ | Plugin architecture |

---

## 🎯 Key Architectural Decisions

### 1. Plugin Architecture
<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_5.png" alt="Plugin Architecture Diagram">
</div>

### 2. Hierarchical Configuration
<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_6.png" alt="Hierarchical Configuration Diagram">
</div>

### 3. Diagnostic-Driven Approach
<div class="diagram-container">
  <img src="../diagrams/C4_Dashboard_diagram_7.png" alt="Diagnostic-Driven Approach Diagram">
</div>

---

## 📚 Documentation Navigation

| Document | Description |
|----------|-------------|
| [C4_Context.md](C4_Context.md) | Detailed context diagram |
| [C4_Container.md](C4_Container.md) | Detailed container diagram |
| [C4_Component.md](C4_Component.md) | Detailed component diagram |
| [C4_Deployment.md](C4_Deployment.md) | Detailed deployment diagram |
| [HumanOperatorGuide.md](HumanOperatorGuide.md) | Guide for human operators |
| [AIContributorGuide.md](AIContributorGuide.md) | Guide for AI contributors |

---

<div align="center">
  
  🏗️ *This architecture dashboard provides a comprehensive, interactive view of the Oracle to SQL Server Conversion Toolkit using the C4 model.*
  
</div>