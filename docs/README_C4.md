# C4 Architecture Documentation
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


## Overview

This directory contains the C4 architecture documentation for the Oracle to SQL Server Conversion Toolkit. The C4 model is a hierarchical way to describe software architecture at four different levels of abstraction:

1. **Context** - System landscape and relationships with external entities
2. **Containers** - High-level technical building blocks and their relationships
3. **Components** - Detailed decomposition of containers
4. **Code** - Implementation details (implementation-specific, not documented here)

## Documentation Files

- [C4_Architecture.md](C4_Architecture.md) - Summary document tying all C4 diagrams together
- [C4_Context.md](C4_Context.md) - Context diagram showing system relationships
- [C4_Container.md](C4_Container.md) - Container diagram showing high-level technical components
- [C4_Component.md](C4_Component.md) - Component diagram showing detailed component relationships
- [C4_Deployment.md](C4_Deployment.md) - Deployment diagram showing runtime deployment

## Purpose

These documents provide a comprehensive architectural overview of the Oracle to SQL Server Conversion Toolkit for:

- Developers who need to understand the system architecture
- Architects who need to evaluate the design
- New team members who need to get up to speed quickly
- Stakeholders who need to understand the technical approach

## Usage

Each document can be read independently, but for the best understanding, we recommend reading them in the following order:

1. [C4_Architecture.md](C4_Architecture.md) - Start with the summary
2. [C4_Context.md](C4_Context.md) - Understand the system context
3. [C4_Container.md](C4_Container.md) - See the high-level components
4. [C4_Component.md](C4_Component.md) - Dive into the detailed components
5. [C4_Deployment.md](C4_Deployment.md) - Understand how the system is deployed

## Diagram Format

The diagrams in these documents are created using Mermaid syntax, which can be rendered by most Markdown viewers that support Mermaid, or by using online Mermaid editors.

## Maintenance

These documents should be updated whenever significant architectural changes are made to the system. They serve as a living documentation of the system architecture.