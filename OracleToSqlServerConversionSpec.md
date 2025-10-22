# Oracle-to-SQL Server Conversion Tool Enhancement Specification

## 1. Scope and Objectives
- Deliver a production-grade conversion tool that translates Oracle database assets (DDL, DML, PL/SQL) into deployable SQL Server artifacts with traceable fidelity.
- Provide an extensible framework that allows teams to add or override conversion behavior without modifying core binaries.
- Embed self-reflection, validation, and observability so that every conversion run produces actionable diagnostics and confidence scores.

## 2. Current State Analysis
### 2.1 Asset Inventory
- **Schemas:** Sample repositories contain HR, FINANCE, and CUSTOM_APPS schemas with partitioned tables, edition-based redefinition artifacts, and cross-schema synonyms.
- **Code Artifacts:** ~400 SQL/PLSQL files including packages, functions, triggers, and analytical reports. Many use Oracle-specific hints and optimizer directives.
- **Operational Scripts:** Deployment scripts rely on `SQL*Plus` commands, substitution variables, and environment-specific parameter files.

### 2.2 Oracle Constructs Observed
| Category | Representative Constructs |
| --- | --- |
| DDL | Composite primary keys with deferrable constraints, interval partitioned tables, object types with nested tables, editioning views |
| DML | `MERGE` with `DELETE WHERE`, bulk `INSERT` with `RETURNING`, multi-table `UPDATE`, `FLASHBACK` queries |
| PL/SQL | Packages using `%TYPE/%ROWTYPE`, autonomous transactions, `PRAGMA EXCEPTION_INIT`, cursor-for loops, dynamic SQL via `EXECUTE IMMEDIATE` |
| Advanced Features | `CONNECT BY` hierarchical queries, analytical functions (`MODEL`, `MATCH_RECOGNIZE`), materialized views with fast refresh, XMLTYPE storage, Spatial (SDO) objects |
| Security | VPD policies (`DBMS_RLS`), fine-grained auditing, database roles and context-based privileges |

### 2.3 Tool Limitations and Gaps
- **Data Types:** Mapping table covers primitive number/string types only. Interval, spatial, XML, object, and collection types fail or default to `NVARCHAR`.
- **Function Translation:** Scalar math/string translations exist but analytic, date, XML, spatial, and package functions are unsupported, resulting in commented placeholders.
- **PL/SQL Conversion:** Views emit `CREATE VIEW` DDL without dependencies; procedures/functions are exported as text comments. Exception logic, record types, and cursors are dropped.
- **Configuration:** Options are hard-coded; no facility for per-environment overrides, feature toggles, or schema-based profiles.
- **Extensibility:** Converter is monolithic with no plugin surface. Custom translations require forking the codebase.
- **Validation:** No automated verification that output compiles on SQL Server. No round-trip or semantic checks. No conversion confidence scoring.
- **Error Handling:** Fail-fast behavior without categorized diagnostics. Logs are plain text with limited context. No correlation IDs or telemetry.

## 3. Detailed Requirements
### 3.1 Oracle Data Type Mapping Specification
Create a definitive matrix stored in configuration, with schema validation and runtime discovery.

| Oracle Type | SQL Server Target | Conversion Notes |
| --- | --- | --- |
| `NUMBER(p,s)` | `DECIMAL(p,s)` up to max precision 38; fallback to `NUMERIC` with warning when `p>38`. |
| `NUMBER` (no precision) | Configurable default (`DECIMAL(38,10)` or `FLOAT`) with project override. |
| `BINARY_FLOAT`/`BINARY_DOUBLE` | `FLOAT(24)` / `FLOAT(53)` with optional CLR emulation for IEEE compliance. |
| `FLOAT` | `FLOAT` maintaining binary precision. |
| `DATE` | `DATETIME` or `DATETIME2` depending on configuration. |
| `TIMESTAMP` variants | `DATETIME2`/`DATETIMEOFFSET`; preserve fractional seconds and TZ offsets. |
| `INTERVAL YEAR TO MONTH` | Two-column representation (`INT years`, `INT months`) or `BIGINT` storing months; include generated computed columns. |
| `INTERVAL DAY TO SECOND` | `TIME` + `INT days` columns or CLR type; provide transformation UDF. |
| `CHAR/VARCHAR2/NCHAR/NVARCHAR2` | `CHAR`, `VARCHAR`, `NCHAR`, `NVARCHAR` with length normalization and max fallback. |
| `CLOB/NCLOB` | `VARCHAR(MAX)` / `NVARCHAR(MAX)` with FILESTREAM toggle. |
| `BLOB` | `VARBINARY(MAX)` with optional file offloading. |
| `RAW/LONG RAW` | `VARBINARY` with length adjustments. |
| `LONG` | `VARCHAR(MAX)` with warning due to legacy status. |
| `XMLTYPE` | `XML` with shredding guidelines and XML schema collection creation. |
| `SDO_GEOMETRY` | `GEOMETRY` or `GEOGRAPHY` with mapping plugin for SRID conversion. |
| Object Types (`CREATE TYPE`) | Flatten to table structures or JSON columns; provide transformation template per type. |
| Collections (`VARRAY`, nested table) | Create relational child tables with foreign keys and sequence/identity mapping. |
| `REF CURSOR` | Map to `TABLE`-valued functions or `SYSNAME` typed outputs using CLR wrappers. |
| User-Defined Types | Require plugin handler registration; emit blocking error with remediation instructions if missing. |

Additional requirements:
- Expose metadata describing lossiness and required manual remediation.
- Allow multiple candidate mappings with priority/condition rules (e.g., `NUMBER` to `INT` when range detected).

### 3.2 Oracle Function Conversion Requirements
- Build a catalog grouped by function class (string, numeric, date, analytic, XML, spatial, package).
- Provide translation strategies: direct mapping, rewrite using SQL Server constructs, or generate helper UDF/CLR.
- Supply conversion examples within documentation to guide users.
- For each function, specify fallback severity (`warning`, `error`, `manual`).

| Oracle Function | SQL Server Strategy | Notes |
| --- | --- | --- |
| `NVL`, `NVL2` | Rewrite using `COALESCE` / `CASE`. |
| `DECODE` | Translate to `CASE` with generated nested expressions. |
| `SYSDATE`/`SYSTIMESTAMP` | Map to `GETDATE()`/`SYSDATETIMEOFFSET()` with timezone awareness. |
| `ADD_MONTHS`, `MONTHS_BETWEEN` | Use `DATEADD`, `DATEDIFF` with precision adjustments; handle `EOMONTH`. |
| Analytic (`LAG`, `LEAD`, `LISTAGG`) | Use window functions, `STRING_AGG` with `WITHIN GROUP`. |
| Hierarchical (`CONNECT BY`) | Convert to recursive CTE with `LEVEL` emulation. |
| `DBMS_RANDOM` | Use `CRYPTO_GEN_RANDOM` or `RAND`; warn on seed differences. |
| `REGEXP_*` | Use `TRANSLATE`, `PATINDEX`, or CLR regex UDFs. |
| XML (`EXTRACTVALUE`) | Map to `XML.value()`; ensure namespace handling. |
| Spatial (`SDO_DISTANCE`) | Convert using `GEOMETRY::STDistance`. |
| Package procedures | Provide translation modules or flag as requiring custom implementation; support plugin-based mapping. |

### 3.3 View and Procedure Conversion Specifications
- **Views:**
  - Preserve column aliases, `WITH CHECK OPTION`, `FOR UPDATE` semantics (flag unsupported features).
  - Track dependencies to order creation scripts and generate stub objects when necessary.
  - Convert materialized views to indexed views or recommend staging tables with replication jobs.
- **Procedures/Functions:**
  - Support translation of control flow (`IF`, `CASE`, `FOR/WHILE loops`, `GOTO`), exception handling (`TRY...CATCH` with error codes), parameter modes (`IN/OUT/IN OUT` → `OUTPUT` parameters).
  - Translate cursors to `DECLARE CURSOR` or set-based operations; flag when cursor-for-update is unsupported.
  - Map record and table types to table variables or temporary tables.
  - Decompose packages: generate schemas for package namespace, convert specification to T-SQL wrapper views/functions, and body to stored procedures/functions.
  - Provide bridging code for triggers, including `INSTEAD OF` vs `AFTER` mapping and pseudo-columns (`:NEW`, `:OLD`).
- **Unsupported Features:**
  - Document fallback actions (e.g., manual porting, CLR integration) and embed TODO markers with file/line references in generated output.

### 3.4 Extensibility Framework Design
- Implement a plugin discovery service:
  - Support manifest (`plugin.json`) and assembly attribute discovery.
  - Allow enabling/disabling plugins via configuration scopes.
  - Provide lifecycle hooks (`initialize`, `beforeArtifact`, `afterArtifact`, `shutdown`).
- Extension points:
  - Data type mapping providers.
  - Function translators with priority ordering.
  - DDL rewrite strategies (views, triggers, constraints).
  - Validation steps and report generators.
- Versioning & Compatibility:
  - Semantic versioning per plugin.
  - Compatibility matrix (minimum converter version, required dependencies).
  - Conflict resolution by priority + explicit overrides.
- Sandboxing:
  - Execution context boundaries with configurable trust levels (full trust vs restricted).
  - Resource quotas (CPU time, memory) for untrusted plugins.

### 3.5 Self-Reflection and Validation Requirements
- Generate machine-readable scorecards (JSON) and human-readable reports (HTML/Markdown) summarizing:
  - Conversion coverage per object type.
  - Confidence scores derived from mapping fidelity, fallback usage, and validation results.
  - Detected anomalies requiring manual review.
- Validation Pipeline:
  - Syntax validation using SQL Server parser/SMO or `sqlcmd` dry runs.
  - Semantic checks verifying constraints, dependencies, and data type compatibility.
  - Optional Oracle-to-SQL Server round-trip using sample data load/extract to validate conversions.
- Feedback Loop:
  - Store historical scorecards for regression comparison.
  - Provide CLI flags to halt deployment when confidence drops below thresholds.

### 3.6 Configuration System Specifications
- Hierarchical configuration layers: `default` → `environment` → `project` → `runtime CLI`.
- Use strongly-typed configuration schemas validated via JSON Schema; include sample templates.
- Support secret resolution via environment variables, Azure Key Vault, or HashiCorp Vault connectors.
- Provide CLI, REST, and SDK access to configuration service with audit logs tracking changes.
- Allow feature toggles for each conversion module (data type, functions, PL/SQL, validation steps) with dependency rules.

### 3.7 Testing Framework Requirements
- **Unit Tests:**
  - Cover type mappings, function translators, and control flow transformations using fixture inputs/expected outputs.
  - Include mutation testing for high-risk converters (data types, exception handling).
- **Integration Tests:**
  - Convert representative schemas (HR, FINANCE) end-to-end and deploy to ephemeral SQL Server instances.
  - Validate dependencies, run sample workloads, capture performance metrics.
- **Golden Master Tests:**
  - Maintain canonical expected outputs per Oracle artifact.
  - Provide diff tooling with semantic comparison (ignoring formatting differences).
- **CI/CD Integration:**
  - Pipeline stages for linting, unit, integration, regression, and performance smoke tests.
  - Publish conversion reports and scorecards as pipeline artifacts.

### 3.8 Error Handling and Logging Specifications
- Logging:
  - Structured JSON logs with correlation IDs and log levels (TRACE, DEBUG, INFO, WARN, ERROR, FATAL).
  - Multiple sinks: console, file, centralized observability (ELK, Azure Monitor, App Insights).
- Error Taxonomy:
  - **Warnings:** Non-blocking issues (fallback conversions, unsupported hints).
  - **Conversion Errors:** Specific artifact failures; continue processing other artifacts; record remediation steps.
  - **Critical Failures:** Infrastructure issues (configuration load, plugin initialization) that halt the run.
- Diagnostics:
  - Include original SQL snippet, converted output fragment, stack trace, plugin/source metadata, and remediation guidance.
  - Emit structured metrics (failure counts, average conversion time) for telemetry dashboards.

## 4. Architecture Decisions
### 4.1 Plugin Architecture
- Adopt an IoC container to manage converter services and plugin registration.
- Provide service contracts (`IDataTypeMapper`, `IFunctionTranslator`, `IArtifactConverter`, `IValidationRule`).
- Use lazy loading with capability descriptors; load plugins on demand based on configuration.
- Implement isolation via AppDomain/.NET AssemblyLoadContext or process boundaries for untrusted plugins.

### 4.2 Configuration Management
- Central configuration service with caching and change notification.
- Support declarative policies (required settings, allowed value ranges) enforced at startup and reload.
- Provide traceability: each resolved setting annotated with source file and override chain.
- Offer dry-run mode to validate configuration without executing conversions.

### 4.3 Validation and Self-Reflection Mechanisms
- Chainable validation pipeline with dependency injection to add/remove steps.
- Confidence scoring algorithm configurable per project; default weighting: mapping fidelity (40%), validation success (30%), fallback frequency (20%), manual review flags (10%).
- Persist validation outcomes to historical store (filesystem, database) for trend analysis.

### 4.4 Extensibility Patterns
- Use strategy pattern for translation behaviors, chain-of-responsibility for fallback handlers, and template method for conversion workflow stages.
- Provide command pattern hooks for CLI/REST automation.
- Offer DSL or metadata-driven rules (YAML) for simple mapping overrides without coding.

### 4.5 Error Handling Strategies
- Central exception mediator normalizing errors into structured payloads.
- Configurable retry policies for transient operations (e.g., validation queries) with exponential backoff.
- Circuit breakers to skip problematic artifacts after threshold failures, while logging context for later remediation.
- Integration with telemetry exporters (OpenTelemetry) for traces and metrics.

## 5. Implementation Roadmap
### Phase 1 – Core Conversion Enhancements (Weeks 1–6)
1. Build comprehensive data type mapping engine with configuration-driven rules.
2. Implement function translation library covering top 80% usage scenarios; add unit tests.
3. Develop view/procedure converter with basic exception translation and logging improvements.
4. Introduce structured logging and error taxonomy; emit diagnostics per artifact.

### Phase 2 – Extensibility Framework (Weeks 7–10)
1. Implement plugin loader, manifest parsing, and lifecycle hooks.
2. Refactor converters to consume interfaces, enabling plugin overrides.
3. Document plugin development workflow and publish reference implementations.
4. Add configuration options to enable/disable plugins and specify priorities.

### Phase 3 – Self-Reflection Capabilities (Weeks 11–14)
1. Build validation pipeline with syntax/semantic checks and round-trip verification.
2. Implement confidence scoring service and anomaly detection heuristics.
3. Generate scorecard/report artifacts; integrate with CLI/CI outputs.
4. Store historical results for trend analysis and regression detection.

### Phase 4 – Testing and Validation (Weeks 15–18)
1. Establish comprehensive unit/integration/golden master suites; integrate with CI/CD.
2. Implement performance benchmarking harness and baseline metrics.
3. Expand error handling tests, simulate failure scenarios, and verify diagnostics/logging coverage.
4. Finalize documentation, configuration templates, and operational runbooks.

## 6. Success Criteria
### 6.1 Conversion Accuracy
- ≥95% of reference schema objects converted without manual intervention.
- 100% of documented data type/function mappings covered by automated tests.
- Less than 5% of converted artifacts flagged for manual remediation per run.

### 6.2 Performance Benchmarks
- Convert 1,000-object schema within 30 minutes on reference hardware; parallel processing reduces baseline runtime by ≥40%.
- Maintain peak memory usage under configurable threshold (default 4 GB) with alerts when exceeded.

### 6.3 Extensibility Validation
- Demonstrate third-party plugin adding new data type mapping without modifying core assemblies.
- Backward compatibility tests confirm plugins built for N-1 version operate with zero code changes.
- Marketplace readiness checklist (documentation, versioning, sandboxing) completed.

### 6.4 Error Handling and Logging Coverage
- 100% of defined error categories validated through automated fault injection.
- Structured logs available in console/file/observability sinks with correlation IDs for every artifact.
- Telemetry dashboards show key KPIs (conversion rate, failure rate, average processing time) with alerting thresholds.

## 7. Validation and Governance
- Establish Architecture Review Board approvals for plugin framework, configuration schema, and telemetry integrations.
- Schedule quarterly review of mapping matrices and function catalogs to incorporate new Oracle/SQL Server features.
- Maintain versioned documentation with changelog and migration guidance for users upgrading between tool releases.

## 8. Risks and Mitigations
| Risk | Impact | Mitigation |
| --- | --- | --- |
| Unsupported niche Oracle features | Conversion gaps, manual effort | Plugin architecture for custom handlers, documentation of manual steps |
| Performance regressions | Slow conversions, user dissatisfaction | Automated benchmarking, performance budgets per release |
| Plugin incompatibilities | Runtime failures | Semantic versioning, compatibility checks, sandboxing |
| Security exposure via plugins | Unauthorized access, data leaks | Trust levels, code signing, sandbox limits, secret management |
| Configuration drift | Inconsistent conversions | Layered configuration with audit logs and schema validation |

## 9. Deliverables
- Updated converter codebase with modular architecture and plugin support.
- Configuration schemas, templates, and validation tooling.
- Comprehensive documentation (developer guides, operations manual, plugin SDK).
- Automated testing suite with CI/CD integration and reporting dashboards.
- Telemetry and logging integrations with dashboards and alerting.

## 10. Glossary
- **CLR:** Common Language Runtime integration for custom SQL Server types/functions.
- **SMO:** SQL Server Management Objects for programmatic management and validation.
- **IoC:** Inversion of Control container managing dependency injection.
- **VPD:** Virtual Private Database (Oracle fine-grained access control).
- **Scorecard:** Self-reflection artifact summarizing conversion confidence and outstanding actions.
