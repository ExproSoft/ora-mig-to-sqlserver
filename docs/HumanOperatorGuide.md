# Oracle-to-SQL Server Conversion Toolkit — Human Operator Guide
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


This guide explains how to install, configure, run, and troubleshoot the Oracle-to-SQL Server conversion toolkit. It is written for engineers and analysts who execute conversions or review the generated output.

## 1. Getting Started

### 1.1. Prerequisites
- Python 3.11 or newer.
- Access to the Oracle source SQL artifacts that should be converted.
- (Optional) Custom plugin packages providing organization-specific mappings or validations.

### 1.2. Installation
```bash
pip install -e .
```
The editable install exposes the `ora2mssql` Python package and registers the `ora2mssql` CLI entry point declared in `pyproject.toml`.

### 1.3. Repository Layout
- `src/ora2mssql/cli.py`: CLI entry point that wires configuration, logging, and the conversion engine.
- `src/ora2mssql/converter.py`: High-level engine orchestrating artifact conversion, plugin loading, and validation.
- `src/ora2mssql/artifacts.py`: Artifact models and view/procedure conversion heuristics.
- `src/ora2mssql/datatypes.py`: Oracle-to-SQL Server data-type mapping rules.
- `src/ora2mssql/functions.py`: Function translation catalog.
- `src/ora2mssql/config.py`: Hierarchical configuration loader.
- `src/ora2mssql/logging.py`: Structured JSON logging utilities.
- `src/ora2mssql/plugins/`: Plugin protocol and loader.
- `src/ora2mssql/validation.py`: Validation pipeline and score calculation.

For a comprehensive understanding of the system architecture, please refer to the C4 architecture documentation in the same directory.

## 2. Running Conversions

### 2.1. Command Overview
```bash
ora2mssql <input paths...> --output <output directory> [--config config.json] [--schema-prefix prefix]
```
- **`<input paths...>`**: Mix of Oracle SQL files and directories containing `.sql` artifacts. Directories are searched recursively.

- **`--output`**: Directory where converted SQL and `scorecard.json` will be written.
- **`--config`**: Optional JSON configuration files. Multiple `--config` flags can be supplied; later files override earlier ones.
- **`--schema-prefix`**: Optional schema prefix to add to all database objects in the converted SQL.

### 2.2. Conversion Outputs

- One `.sql` file per input artifact. When directories are supplied, output filenames reflect the relative path using underscores (e.g., `views/monthly/report.sql` → `views_monthly_report.sql`).

- `scorecard.json` summarizing diagnostics, environment metadata, and a confidence score.

### 2.3. Exit Codes and Logging
- The CLI returns `0` on success. Critical failures raise a `ConversionError` and exit non-zero.
- Logs stream to stdout as newline-delimited JSON containing log level, timestamp, and contextual metadata.

## 3. Configuration

Use configuration files to set defaults and enable extensions. The loader merges files in the order provided, so later entries win.

```json
{
  "environment": "qa",
  "confidence_threshold": 0.8,
  "schema_prefix": "myschema",
  "plugin_paths": ["acme.plugins.custom"],
  "data_type_defaults": {
    "NUMBER": {"precision": 12, "scale": 4}
  },
  "feature_flags": {
    "emit_try_catch": true
  }
}
```

Key options:
- `environment`: Label recorded in the scorecard for traceability.
- `confidence_threshold`: Downstream tooling can use this to halt deployments when conversions are low confidence.
- `schema_prefix`: Default schema prefix for all database objects.
- `plugin_paths`: Import paths for conversion plugins. Each module must expose a `register()` factory returning a `ConverterPlugin` implementation.
- `data_type_defaults`: Metadata values injected when Oracle DDL omits explicit precision/scale.
- `feature_flags`: Arbitrary toggles consumed by custom plugins or future engine features.

## 4. Conversion Behavior

### 4.1. Data Types
`DataTypeMapper` applies mapping rules in registration order. Organization-specific rules can be registered by plugins, with most-specific rules appended last. If no mapping is found, diagnostics with code `DATATYPE_UNMAPPED` are emitted.

### 4.2. Functions
`FunctionCatalog` exposes Oracle function translations. The default catalog covers `NVL`, `DECODE`, and `SYSDATE`. Unhandled functions produce diagnostics with code `FUNCTION_UNSUPPORTED` so reviewers can implement custom logic.

### 4.3. Views & Procedures
`ArtifactConverter` performs several conversion operations:
- Views: `NVL` to `ISNULL`, `DECODE` to `CASE`, `SYSDATE` to `GETDATE()`.
- Procedures: `EXCEPTION` blocks become `BEGIN CATCH` placeholders.
- Schema prefixing: All object references are prefixed with the specified schema.
- Data type conversions: Oracle types are mapped to SQL Server equivalents.
- Syntax adjustments: Oracle-specific syntax is converted to SQL Server equivalents.

These heuristics are intentionally simple; use plugins or post-processing for production-ready transformations.

## 5. Schema Prefixing

The toolkit supports adding a schema prefix to all database objects. This can be specified either:
1. Via the `--schema-prefix` command line option
2. Via the `schema_prefix` configuration option

When schema prefixing is enabled:
- All CREATE statements (views, tables, procedures, etc.) will include the schema prefix
- All object references in FROM, JOIN, INSERT, UPDATE, and DELETE statements will include the schema prefix
- Comments and extended properties will reference the correct schema

## 6. Validation and Scorecards

- Validators run after conversion and can append diagnostics or enforce blocking rules.
- The built-in syntax validator flags artifacts without a `CREATE` statement.
- The confidence score starts at 1.0 and deducts equally for each non-warning diagnostic (errors or critical issues) relative to the number of artifacts.
- Review `scorecard.json` to understand overall readiness and to triage outstanding diagnostics.

## 7. Extending the Toolkit

1. Create a module that exposes a `register()` function returning an object implementing the `ConverterPlugin` protocol.
2. Implement `register_types`, `register_functions`, and `register_validations` to customize mappings and validations.
3. Add the module path to the `plugin_paths` list in configuration. The engine logs `plugin_loaded` events for observability.

Plugins can also tap into feature flags or configuration defaults to drive custom behaviors.

## 8. Testing

- Run `pytest` to execute unit tests covering data type mappings, function translation, validation pipeline, and plugin discovery behaviors.
- Add new tests alongside new features to maintain coverage and guard against regressions.

## 9. Troubleshooting Checklist

| Symptom | Likely Cause | Resolution |
| --- | --- | --- |
| `DATATYPE_UNMAPPED` diagnostics | Oracle type lacks mapping | Register custom mapping via plugin or submit enhancement |
| `FUNCTION_UNSUPPORTED` diagnostics | Function not translated | Implement translation in a plugin or add to default catalog |
| Conversion confidence too low | Many non-warning diagnostics | Triage diagnostics, enhance mappings, or adjust configuration |
| Plugin not loaded | Import failure or missing methods | Inspect logs for `plugin_import_failed` or `plugin_incomplete` and fix module |
| Schema prefixing not working | Incorrect configuration or command line option | Verify `--schema-prefix` option or `schema_prefix` config value |

For additional guidance, refer to the comprehensive specification in `OracleToSqlServerConversionSpec.md` and the C4 architecture documentation in the docs directory.