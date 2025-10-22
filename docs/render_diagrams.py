#!/usr/bin/env python3
"""
Script to extract Mermaid diagrams from documentation files and render them as images.
"""

import os
import re
import subprocess
import shutil
from pathlib import Path
import sys

def create_diagrams_directory():
    """Create a directory to store rendered diagrams."""
    diagrams_dir = Path("diagrams")
    diagrams_dir.mkdir(exist_ok=True)
    return diagrams_dir

def extract_mermaid_diagrams(file_path):
    """
    Extract all Mermaid diagrams from a markdown file.
    
    Args:
        file_path (str): Path to the markdown file
        
    Returns:
        list: List of tuples containing (diagram_content, diagram_index)
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Pattern to match Mermaid code blocks
    pattern = r'```mermaid\s*\n(.*?)\n\s*```'
    diagrams = re.findall(pattern, content, re.DOTALL)
    
    return diagrams

def save_diagram_as_mmd(diagram_content, filename):
    """
    Save diagram content to a .mmd file.
    
    Args:
        diagram_content (str): The Mermaid diagram content
        filename (str): Output filename
    """
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(diagram_content)

def render_diagram(mmd_file, output_file):
    """
    Render a Mermaid diagram file to PNG using mermaid-cli.
    
    Args:
        mmd_file (str): Path to the .mmd file
        output_file (str): Path to the output PNG file
        
    Returns:
        bool: True if successful, False otherwise
    """
    # Check if we should use npx (for local installation)
    use_npx = os.environ.get('MERMAID_USE_NPX', '0') == '1'
    
    try:
        cmd = []
        if use_npx:
            cmd = ['npx', 'mmdc']
        else:
            # Try to use mmdc directly first
            cmd = ['mmdc']
            
        cmd.extend([
            '-i', mmd_file,
            '-o', output_file,
            '-b', 'white',
            '-t', 'default'
        ])
        
        # Try to render with white background
        result = subprocess.run(cmd, check=True, capture_output=True, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error rendering {mmd_file}: {e}")
        print(f"stderr: {e.stderr}")
        return False
    except FileNotFoundError:
        # If mmdc is not found, try with full path on Windows
        try:
            # Try with full path on Windows
            cmd = ['C:\\Users\\Dream Machines\\AppData\\Roaming\\npm\\mmdc.cmd']
            cmd.extend([
                '-i', mmd_file,
                '-o', output_file,
                '-b', 'white',
                '-t', 'default'
            ])
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            if use_npx:
                print("npx mmdc not found. Please install mermaid-cli locally with: npm install @mermaid-js/mermaid-cli")
            else:
                print("Mermaid CLI (mmdc) not found. Please install it with: npm install -g @mermaid-js/mermaid-cli")
                print("Or install locally with: npm install @mermaid-js/mermaid-cli")
            if isinstance(e, subprocess.CalledProcessError):
                print(f"Error: {e}")
                print(f"stderr: {e.stderr}")
            return False

def update_documentation_with_images(doc_file, image_mappings):
    """
    Update documentation file to reference rendered images instead of Mermaid code.
    
    Args:
        doc_file (str): Path to the documentation file
        image_mappings (dict): Mapping of diagram content to image paths
    """
    with open(doc_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace each Mermaid block with image reference
    for diagram_content, image_path in image_mappings.items():
        # Create the pattern to match the exact diagram
        escaped_content = re.escape(diagram_content.strip())
        pattern = rf'```mermaid\s*\n\s*{escaped_content}\s*\n\s*```'
        
        # Replace with image reference
        replacement = f"![Diagram]({image_path})"
        content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    
    # Write updated content back to file
    with open(doc_file, 'w', encoding='utf-8') as f:
        f.write(content)

def process_documentation_file(file_path, diagrams_dir):
    """
    Process a single documentation file to extract and render diagrams.
    
    Args:
        file_path (str): Path to the documentation file
        diagrams_dir (Path): Directory to store rendered diagrams
    """
    print(f"Processing {file_path}...")
    
    # Extract diagrams
    diagrams = extract_mermaid_diagrams(file_path)
    
    if not diagrams:
        print(f"No diagrams found in {file_path}")
        return
    
    print(f"Found {len(diagrams)} diagram(s) in {file_path}")
    
    # Prepare for image mapping
    image_mappings = {}
    
    # Process each diagram
    for i, diagram in enumerate(diagrams, 1):
        # Create base filename
        base_name = Path(file_path).stem
        diagram_name = f"{base_name}_diagram_{i}"
        
        # Save as .mmd file
        mmd_file = diagrams_dir / f"{diagram_name}.mmd"
        save_diagram_as_mmd(diagram, mmd_file)
        
        # Render to PNG
        png_file = diagrams_dir / f"{diagram_name}.png"
        relative_png_path = f"diagrams/{diagram_name}.png"
        
        if render_diagram(str(mmd_file), str(png_file)):
            print(f"Rendered: {png_file}")
            image_mappings[diagram] = relative_png_path
        else:
            print(f"Failed to render: {mmd_file}")
    
    # Update documentation file with image references
    if image_mappings:
        update_documentation_with_images(file_path, image_mappings)
        print(f"Updated {file_path} with image references")

def main():
    """Main function to process all documentation files."""
    print("Mermaid Diagram Renderer for C4 Architecture Documentation")
    print("=" * 60)
    
    # Create diagrams directory
    diagrams_dir = create_diagrams_directory()
    print(f"Created/verified diagrams directory: {diagrams_dir}")
    
    # List of documentation files to process (relative to docs/ directory)
    doc_files = [
        "docs/C4_Context.md",
        "docs/C4_Container.md",
        "docs/C4_Component.md",
        "docs/C4_Deployment.md",
        "docs/Beautiful_C4_Viewer.md",
        "docs/Enhanced_C4_Viewer.md",
        "docs/C4_Dashboard.md"
    ]
    
    # Process each documentation file
    for doc_file in doc_files:
        full_path = Path(doc_file)
        if full_path.exists():
            process_documentation_file(full_path, diagrams_dir)
        else:
            print(f"File not found: {doc_file}")
    
    print("\nDiagram rendering complete!")
    print(f"Rendered diagrams are stored in: {diagrams_dir}")
    print("Documentation files have been updated with image references.")

if __name__ == "__main__":
    main()