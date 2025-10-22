# C4 Model Levels
<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>


The C4 model is a hierarchical approach to software architecture documentation that describes a system at four different levels of abstraction.

```mermaid
graph TD
    A[C4 Model] --> B[Context]
    A --> C[Containers]
    A --> D[Components]
    A --> E[Code]
    
    B --> B1[Users & External Systems]
    C --> C1[High-level Technical Building Blocks]
    D --> D1[Detailed Components & Relationships]
    E --> E1[Implementation Details]
    
    style A fill:#FF6B6B,stroke:#333
    style B fill:#4ECDC4,stroke:#333
    style C fill:#45B7D1,stroke:#333
    style D fill:#96CEB4,stroke:#333
    style E fill:#FFEAA7,stroke:#333
    style B1 fill:#DDA0DD,stroke:#333
    style C1 fill:#DDA0DD,stroke:#333
    style D1 fill:#DDA0DD,stroke:#333
    style E1 fill:#DDA0DD,stroke:#333
```

## Level 1: Context (C4_Context.md)

The context diagram shows the system as a single box and its relationships with external users and systems. It's the 10,000-foot view that answers:

- What is the system?
- Who uses it?
- What other systems does it interact with?

## Level 2: Containers (C4_Container.md)

The container diagram zooms into the system and shows the high-level technical building blocks (containers) that make up the system. It addresses:

- What are the major technical components?
- How do they interact?
- What technologies are used?

## Level 3: Components (C4_Component.md)

The component diagram zooms into individual containers to show the components that make up each container. It details:

- What components exist within each container?
- How do components interact?
- What are the responsibilities of each component?

## Level 4: Code (Not Documented)

The code level shows the implementation details of components, such as classes, interfaces, and methods. This level is typically covered by:

- Source code
- Detailed technical documentation
- API documentation

## Benefits of C4 Model

1. **Multiple Perspectives**: Different stakeholders can focus on the level most relevant to them
2. **Scalability**: Works for both small and large systems
3. **Consistency**: Provides a standard approach to architecture documentation
4. **Progressive Disclosure**: Readers can drill down from high-level to detailed views
5. **Tool Support**: Many tools support C4 model diagramming