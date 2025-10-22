# C4 Deployment Diagram - Oracle to SQL Server Conversion Toolkit
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


## Overview

This document shows the deployment architecture of the Oracle to SQL Server Conversion Toolkit, including the runtime environment and deployment considerations.

## Deployment View

![Diagram](diagrams/C4_Deployment_diagram_1.png)

## Deployment Scenarios

### Development Deployment
1. **Developer Workstation**: Developers work on their local machines with Python 3.11+ installed
2. **Source Code Repository**: The toolkit source code is maintained in a version control system
3. **Test Suite**: Automated tests are executed during development to ensure quality
4. **Documentation**: Documentation is maintained alongside the code for easy access

### Production Deployment
1. **Build Server**: The toolkit is packaged on a build server for distribution
2. **Packaged Application**: The toolkit is distributed as a packaged application
3. **Target Deployment Environment**: The toolkit is deployed to the environment where conversions will be executed
4. **Converted SQL Artifacts**: The output of the conversion process
5. **Configuration Files**: Environment-specific configuration files
6. **Plugin Modules**: Custom plugin modules for organization-specific conversions

## Infrastructure Requirements

### Minimum Requirements
- **Operating System**: Windows, Linux, or macOS
- **Python Version**: 3.11 or newer
- **Disk Space**: 100MB for application, additional space for input/output files
- **Memory**: 512MB RAM minimum, 2GB recommended for large conversions

### Recommended Specifications
- **Operating System**: Latest stable versions of Windows, Linux, or macOS
- **Python Version**: 3.11 or newer
- **Disk Space**: 1GB for application and temporary files
- **Memory**: 4GB RAM or more for large conversions
- **CPU**: Multi-core processor for parallel processing capabilities

## Deployment Steps

### Installation
1. Install Python 3.11 or newer
2. Clone or download the source code repository
3. Install the package in editable mode: `pip install -e .`
4. Verify installation by running the test suite: `pytest`

### Configuration
1. Create configuration files as needed for the target environment
2. Configure plugin paths if custom plugins are required
3. Set environment-specific settings such as schema prefixes

### Execution
1. Prepare Oracle SQL artifacts for conversion
2. Run the conversion tool with appropriate parameters:
   ```
   ora2mssql <input paths...> --output <output directory> [--config config.json] [--schema-prefix prefix]
   ```
3. Review the generated scorecard and converted artifacts
4. Deploy converted artifacts to SQL Server

## Scalability Considerations

### Horizontal Scaling
- The toolkit can process multiple files in parallel
- Multiple instances can be run simultaneously on different artifact sets
- Batch processing can be implemented for large-scale conversions

### Vertical Scaling
- Memory usage increases with the size and complexity of artifacts
- CPU usage can be optimized with parallel processing
- Disk I/O can be optimized with SSD storage for temporary files

## Security Considerations

### Data Protection
- The toolkit processes files locally without sending data to external services
- Sensitive data in SQL artifacts remains within the deployment environment
- Configuration files may contain sensitive information and should be protected

### Access Control
- File system permissions should be properly configured
- Only authorized users should have access to execute conversions
- Plugin modules should be reviewed for security before deployment

### Audit and Logging
- Structured JSON logs provide detailed information about conversion processes
- Logs can be configured to include audit information
- Diagnostic information helps with troubleshooting and security analysis