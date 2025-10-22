# 📊 Diagram Rendering Guide for C4 Architecture Documentation

This guide explains how to render the Mermaid diagrams in the C4 architecture documentation as images for better visualization and sharing.

## 🎯 Purpose

The C4 architecture documentation contains Mermaid diagram syntax that needs to be rendered as images for:
1. Better visualization in environments that don't support Mermaid rendering
2. Sharing in presentations and reports
3. Printing documentation with visible diagrams
4. Ensuring consistent appearance across different platforms

## ⚠️ Prerequisites

Before rendering diagrams, you need to install the Mermaid CLI tool:

1. **Install Node.js** (if not already installed):
   - Download from [nodejs.org](https://nodejs.org/)
   - LTS version is recommended

2. **Install Mermaid CLI**:
   ```bash
   npm install -g @mermaid-js/mermaid-cli
   ```

3. **Verify installation**:
   ```bash
   mmdc --version
   ```

If you encounter issues with the global installation, you can also install it locally:
```bash
npm install @mermaid-js/mermaid-cli
# Then use: npx mmdc instead of mmdc
```

## 🛠️ Rendering Methods

### Method 1: Online Mermaid Live Editor

1. Go to [Mermaid Live Editor](https://mermaid.live)
2. Copy the Mermaid code from any documentation file
3. Paste it into the editor
4. Export as SVG, PNG, or PDF

### Method 2: VS Code with Mermaid Extension

1. Install the "Mermaid Preview Enhancement" extension in VS Code
2. Open any documentation file
3. Use `Ctrl+Shift+V` to preview Mermaid diagrams
4. Right-click and save as image

### Method 3: Command Line with Mermaid CLI

1. Install Mermaid CLI globally:
   ```bash
   npm install -g @mermaid-js/mermaid-cli
   ```

2. Convert Mermaid code to images:
   ```bash
   # Extract Mermaid code to a .mmd file first, then:
   mmdc -i diagram.mmd -o diagram.png
   ```

If you installed locally, use:
```bash
npx mmdc -i diagram.mmd -o diagram.png
```

### Method 4: Automated Scripts (Recommended)

This repository includes automated scripts to extract and render all diagrams:

**For Windows:**
```cmd
docs\render_diagrams.bat
```

**For Linux/Mac:**
```bash
docs/render_diagrams.sh
```

**Direct Python execution:**
```bash
python docs/render_diagrams.py
```

These scripts will:
1. Extract all Mermaid diagrams from documentation files
2. Render them as PNG images
3. Update documentation files to reference the rendered images

Note: The scripts will attempt to install Mermaid CLI if it's not found.

## 📁 Diagram Inventory

Here's a list of all diagrams that need rendering:

### C4_Context.md
1. System Context diagram (graph TB)

### C4_Container.md
1. Container View diagram (graph TB)

### C4_Component.md
1. Component View diagram (graph TB)

### C4_Deployment.md
1. Deployment View diagram (graph TB)

### Beautiful_C4_Viewer.md
1. System Context diagram
2. Container View diagram
3. Component View diagram
4. Deployment View diagram
5. Core Conversion Pipeline diagram

### Enhanced_C4_Viewer.md
1. System Context diagram
2. Container View diagram
3. Component View diagram
4. Deployment View diagram
5. Core Conversion Pipeline diagram
6. Plugin Architecture diagram
7. Hierarchical Configuration diagram
8. Diagnostic-Driven Approach diagram

### C4_Dashboard.md
1. System Context diagram
2. Container View diagram
3. Component View diagram
4. Deployment View diagram
5. Plugin Architecture diagram
6. Hierarchical Configuration diagram
7. Diagnostic-Driven Approach diagram

## 🖼️ Recommended Image Specifications

- **Format**: PNG for web viewing, SVG for scalability
- **Background**: White (#FFFFFF) for consistency
- **Resolution**: 300 DPI for printing
- **Size**: Maintain aspect ratio, width ~800-1200px for web

## 📋 Successor's Action Items

1. **Inventory Creation**: List all diagrams that need rendering
2. **Rendering Process**: Choose and implement one of the methods above
3. **Image Storage**: Store rendered images in a dedicated `diagrams/` folder
4. **Documentation Update**: Update documentation files to reference images
5. **Automation**: Create scripts for future diagram updates

## 🔄 Update Process

When documentation is updated:

1. Identify new or modified diagrams
2. Render updated diagrams
3. Replace old image files
4. Update documentation references
5. Verify all diagrams display correctly

## 📝 Example Documentation Update

Replace Mermaid code blocks with image references:

```markdown
<!-- Before -->
```mermaid
graph TB
    A[Component] --> B[Other Component]
```

<!-- After -->
![Component Diagram](diagrams/component_diagram_1.png)
```

## 🎨 Style Guide for Diagrams

- Use consistent colors across all diagrams
- Maintain C4 model color scheme:
  - People: #FFE4C4 (Light Salmon)
  - Systems: #FFB6C1 (Light Pink)
  - Containers: #98FB98 (Pale Green)
  - Components: #87CEEB (Sky Blue)
  - Internal components: #DDA0DD (Plum)

## 📤 Distribution

- Include rendered images in version control
- Provide both source (.mmd) and rendered (.png/.svg) files
- Document the rendering process for team members

## 🤖 Automated Rendering Scripts

### render_diagrams.py
Main Python script that:
- Extracts Mermaid diagrams from all documentation files
- Renders them as PNG images using Mermaid CLI
- Updates documentation files to reference rendered images

### render_diagrams.bat
Windows batch script that:
- Checks for required dependencies
- Installs Mermaid CLI if needed
- Runs the Python rendering script

### render_diagrams.sh
Linux/Mac shell script that:
- Checks for required dependencies
- Installs Mermaid CLI if needed
- Runs the Python rendering script

## ❓ Troubleshooting

### Mermaid CLI Installation Issues
1. Ensure Node.js is installed
2. Try installing with `npm install -g @mermaid-js/mermaid-cli`
3. If permission issues occur, try:
   ```bash
   sudo npm install -g @mermaid-js/mermaid-cli
   ```
4. Or install locally:
   ```bash
   npm install @mermaid-js/mermaid-cli
   ```

### Diagram Rendering Issues
1. Check that the .mmd file is valid Mermaid syntax
2. Ensure sufficient memory is available
3. Try rendering with different output formats:
   ```bash
   mmdc -i diagram.mmd -o diagram.svg
   ```

### Script Execution Issues
1. Ensure Python 3.6+ is installed
2. Check file permissions on scripts
3. Verify all documentation files exist

---

*This guide ensures that future maintainers can easily render and update diagrams in the C4 architecture documentation.*