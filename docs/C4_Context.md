<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>

# C4 Context Diagram - Oracle to SQL Server Conversion Toolkit

## Purpose

The Oracle to SQL Server Conversion Toolkit is a software tool designed to assist with migrating Oracle database artifacts (DDL, DML, PL/SQL) into deployable SQL Server artifacts. The toolkit provides automated conversion capabilities with traceable fidelity, extensibility for custom mappings, and self-reflection features for validation and confidence scoring.

## Scope

The system scope includes:
- Converting Oracle SQL artifacts (views, procedures, functions) to SQL Server equivalents
- Mapping Oracle data types to SQL Server data types
- Translating Oracle-specific functions to SQL Server equivalents
- Providing extensibility through a plugin architecture
- Generating validation reports and confidence scores
- Supporting schema prefixing for organized object deployment

## External Entities

<div class="diagram-container">
  <img src="../diagrams/C4_Context_diagram_1.png" alt="C4 Context Diagram">
</div>

## Key System Dependencies

1. **Oracle Database Artifacts**: Source artifacts that need to be converted
2. **SQL Server Database**: Target environment where converted artifacts will be deployed
3. **Plugin Repository**: Extension modules that provide custom conversion rules
4. **Configuration Files**: JSON files that control conversion behavior and settings

## System Characteristics

- **Technology**: Python 3.11+
- **Extensibility**: Plugin-based architecture
- **Validation**: Built-in validation pipeline with confidence scoring
- **Configuration**: Hierarchical JSON-based configuration system
- **Output**: Converted SQL artifacts and machine-readable scorecards