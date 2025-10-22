#!/bin/bash

# Shell script to render Mermaid diagrams in C4 documentation

echo "Mermaid Diagram Renderer for C4 Architecture Documentation"
echo "========================================================"

# Check if Python is available
if ! command -v python3 &> /dev/null
then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.6 or later"
    exit 1
fi

# Check if mermaid-cli is available
echo "Checking for Mermaid CLI..."
if ! command -v mmdc &> /dev/null
then
    echo "Mermaid CLI not found. Checking for local installation..."
    # Check if locally installed
    if ! npm list @mermaid-js/mermaid-cli &> /dev/null
    then
        echo "Installing Mermaid CLI..."
        npm install -g @mermaid-js/mermaid-cli
        if [ $? -ne 0 ]; then
            echo "Error: Failed to install Mermaid CLI"
            echo "Please install it manually with: npm install -g @mermaid-js/mermaid-cli"
            echo "Or install locally with: npm install @mermaid-js/mermaid-cli"
            exit 1
        fi
    else
        echo "Using locally installed Mermaid CLI"
        export MERMAID_USE_NPX=1
    fi
else
    echo "Found globally installed Mermaid CLI"
    export MERMAID_USE_NPX=0
fi

echo "Starting diagram rendering process..."

# Run the Python script
python3 render_diagrams.py

if [ $? -eq 0 ]; then
    echo ""
    echo "Diagram rendering completed successfully!"
    echo "Check the 'diagrams' folder for rendered images"
else
    echo ""
    echo "Error occurred during diagram rendering"
    exit 1
fi