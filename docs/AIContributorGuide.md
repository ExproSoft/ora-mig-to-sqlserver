# Oracle-to-SQL Server Conversion Toolkit — AI Contributor Guide
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


This document equips AI-based contributors with the context required to modify or extend the conversion toolkit safely. It summarizes architectural contracts, coding conventions, and validation steps expected when generating patches.

## 1. Architectural Overview

The toolkit is organized as a set of composable subsystems:
- **`cli.py`** — Creates the CLI surface, binds configuration, orchestrates conversion, writes artifacts, and emits structured logs.
- **`converter.py`** — Hosts the `ConversionEngine` and `ConversionResult` data structure, manages plugin loading, and runs the validation pipeline.
- **`artifacts.py`** — Defines the `Artifact` value object and naive conversion heuristics for views and procedures.
- **`datatypes.py`** — Implements `MappingRule` and `DataTypeMapper` to translate Oracle types to SQL Server equivalents while emitting diagnostics.
- **`functions.py`** — Maintains the `FunctionCatalog` and default Oracle function translations.
- **`validation.py`** — Provides the validation pipeline, syntax validator, and confidence scoring logic.
- **`scorecard.py`** — Serializes diagnostics into a JSON scorecard for downstream tooling.
- **`logging.py`** — Supplies a minimal JSON logger (`JsonLogger`) and context helpers used throughout the engine.
- **`plugins/`** — Contains the plugin protocol (`ConverterPlugin`) and discovery logic (`PluginLoader`).

All modules share the diagnostic taxonomy defined in `errors.py`.

For a comprehensive understanding of the system architecture, please refer to the C4 architecture documentation in the docs directory.

## 2. Coding Conventions

- Prefer dataclasses with `slots=True` for lightweight domain objects.
- Use explicit imports within the `ora2mssql` package; avoid circular dependencies by isolating shared abstractions in dedicated modules.
- Emit diagnostics using the `Diagnostic` dataclass and `Severity` enum instead of plain strings or exceptions.
- Maintain deterministic behavior — avoid non-deterministic ordering when iterating over dicts or sets unless order is irrelevant.
- When augmenting logging, stick to structured JSON key/value pairs to preserve machine readability.

## 3. Extension Points & Contracts

### 3.1. Data Type Mapping
- Register new `MappingRule` instances via `DataTypeMapper.register`.
- Preserve rule ordering semantics: the last registered rule that matches metadata wins.
- Include `notes` when a mapping is heuristic or lossy so diagnostics inform reviewers.

### 3.2. Function Translation
- Provide translations as `Translation` objects with a callable that receives the original argument tuple.
- Handle argument validation within translator callables and raise informative errors for malformed inputs.
- Add diagnostics when returning heuristic results so downstream processes can gauge reliability.

### 3.3. Plugin Loading
- Plugin modules must expose a top-level `register()` factory returning an object implementing `ConverterPlugin`.
- Ensure new plugin hooks are backward compatible; update `PluginLoader` contract documentation if additional lifecycle methods are introduced.

### 3.4. Validation Pipeline
- Validators accept a `ValidationContext` and yield zero or more `Diagnostic` instances.
- Validators should be pure functions without side effects beyond diagnostics.
- When introducing new validations, update testing fixtures and ensure the confidence score logic still reflects the intended penalties.

## 4. Configuration Handling

- `ConfigLoader.merge()` collapses layered mappings; modifications must preserve deterministic override order.
- Use `ConfigLoader.overlay()` for deep-merge behavior and keep recursive merging limited to nested mappings.
- New configuration fields should default sensibly to avoid breaking existing deployments.

## 5. Testing Expectations

When generating changes, update or add tests under `tests/` that assert the new behavior. Run `pytest` and capture output for the final summary. Tests currently exercise:
- Data type mapping precedence and error handling (`tests/test_datatypes.py`).
- Function translation coverage and fallbacks (`tests/test_functions.py`).
- Conversion engine orchestration, validation, and plugin integration (`tests/test_validation.py`).

## 6. Documentation Duties

- Update `OracleToSqlServerConversionSpec.md` and `TASKS.md` if the change affects scope, requirements, or task status.
- Maintain synchronization between this guide and human-facing documentation to prevent conflicting instructions.
- Update C4 architecture documentation when making significant architectural changes.

## 7. Self-Review Checklist for AI Agents

Before submitting patches:
1. **Static Review** — Ensure code compiles and passes `pytest` locally.
2. **Diagnostics** — Confirm new code surfaces appropriate diagnostics with meaningful codes and remediation hints.
3. **Logging** — Add structured log entries for new operational paths where observability would aid debugging.
4. **Configurability** — Gate experimental features behind configuration flags when appropriate.
5. **Backward Compatibility** — Avoid breaking existing plugins or CLI workflows; document any intentional breaking change clearly.
6. **Documentation** — Update relevant human and AI guides when behavior or workflows change.
7. **Architecture Documentation** — Update C4 diagrams and documentation when making architectural changes.

By following this guide, AI contributors can extend the conversion toolkit coherently and provide reviewers with predictable, well-tested changes.