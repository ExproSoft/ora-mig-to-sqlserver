# 📊 Rendered Diagrams

This folder contains rendered images of the Mermaid diagrams from the C4 architecture documentation.

## 📁 Folder Structure

- `*.png` - Rendered diagram images
- `*.mmd` - Mermaid source files for each diagram

## 🌐 Viewing Documentation with Diagrams

To view the documentation with rendered diagrams:

1. **Open HTML Dashboard**: 
   - Open `docs/index.html` in your web browser for an interactive dashboard
   - Open `docs/diagram_gallery.html` to see all diagrams in one place

2. **View Individual Documentation Files**:
   - Open any Markdown file in the `docs/` folder in a browser
   - The files include CSS styling and navigation headers for better viewing

3. **Web Server Method** (Recommended):
   ```bash
   # From the project root directory
   python -m http.server 8000
   # Then open http://localhost:8000/docs/index.html in your browser
   ```

## 🎯 Purpose

These rendered images ensure that:

1. Diagrams are visible in all Markdown viewers
2. Documentation can be shared and printed with visible diagrams
3. Consistent appearance across different platforms
4. No dependency on Mermaid rendering capabilities

## 📝 Naming Convention

Files follow the pattern: `{document_name}_diagram_{number}.{extension}`

For example:
- `C4_Context_diagram_1.png` - First diagram from C4_Context.md
- `C4_Container_diagram_1.mmd` - Mermaid source for first diagram from C4_Container.md

## 🛠️ Updating Diagrams

When documentation is updated:

1. Run the appropriate rendering script
2. New images will be generated automatically
3. Documentation files will be updated with image references

## 📚 Reference

For more information about the rendering process, see:
[Diagram Rendering Guide](../docs/DIAGRAM_RENDERING_GUIDE.md)