#!/usr/bin/env python3
"""
Script to add navigation header and CSS link to all documentation files.
"""

import os
from pathlib import Path

# Navigation header to add to all files
NAVIGATION_HEADER = '''<link rel="stylesheet" href="style.css">

<div class="nav-top">
  <a href="index.html">🏠 Dashboard</a>
  <a href="C4_Navigation.md">🧭 Navigation</a>
  <a href="C4_Dashboard.md">📊 C4 Dashboard</a>
  <a href="diagram_gallery.html">📐 Diagram Gallery</a>
  <a href="../OracleToSqlServerConversionSpec.md">📋 Specification</a>
</div>
'''

def add_navigation_to_file(file_path):
    """
    Add navigation header to a documentation file.
    
    Args:
        file_path (str): Path to the documentation file
    """
    # Read the file content
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Check if navigation header is already present
    if '<div class="nav-top">' in content:
        print(f"Navigation already present in {file_path}")
        return
    
    # Add navigation header after the first line (title)
    lines = content.split('\n')
    
    # Find the first header (usually the title)
    insert_position = 0
    for i, line in enumerate(lines):
        if line.startswith('# ') or line.startswith('<link'):
            insert_position = i + 1
            break
    
    # Insert navigation header
    lines.insert(insert_position, NAVIGATION_HEADER)
    
    # Write updated content back to file
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
    print(f"Added navigation to {file_path}")

def main():
    """Main function to process all documentation files."""
    print("Adding navigation headers to documentation files...")
    
    # List of documentation files to process
    doc_files = [
        "C4_Context.md",
        "C4_Container.md",
        "C4_Component.md",
        "C4_Deployment.md",
        "Beautiful_C4_Viewer.md",
        "Enhanced_C4_Viewer.md",
        "C4_Architecture.md",
        "C4_Summary.md",
        "C4_Levels.md",
        "C4_KeyComponents.md",
        "C4_Navigation.md",
        "README_C4.md",
        "HumanOperatorGuide.md",
        "AIContributorGuide.md"
    ]
    
    # Process each documentation file
    for doc_file in doc_files:
        full_path = Path("docs") / doc_file
        if full_path.exists():
            add_navigation_to_file(full_path)
        else:
            print(f"File not found: {full_path}")
    
    print("Navigation headers added successfully!")

if __name__ == "__main__":
    main()