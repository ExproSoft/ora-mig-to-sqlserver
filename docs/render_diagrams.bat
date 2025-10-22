@echo off
REM Batch script to render Mermaid diagrams in C4 documentation

echo Mermaid Diagram Renderer for C4 Architecture Documentation
echo ========================================================

REM Check if Python is available
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.6 or later
    pause
    exit /b 1
)

REM Check if mermaid-cli is available
echo Checking for Mermaid CLI...
mmdc --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Mermaid CLI not found. Checking for local installation...
    REM Check if locally installed
    node -e "require('@mermaid-js/mermaid-cli')" >nul 2>&1
    if %errorlevel% neq 0 (
        echo Installing Mermaid CLI...
        npm install -g @mermaid-js/mermaid-cli
        if %errorlevel% neq 0 (
            echo Error: Failed to install Mermaid CLI
            echo Please install it manually with: npm install -g @mermaid-js/mermaid-cli
            echo Or install locally with: npm install @mermaid-js/mermaid-cli
            pause
            exit /b 1
        )
    ) else (
        echo Using locally installed Mermaid CLI
        set USE_NPX=1
    )
) else (
    echo Found globally installed Mermaid CLI
    set USE_NPX=0
)

echo Starting diagram rendering process...

REM Run the Python script with environment variable
if %USE_NPX% equ 1 (
    set MERMAID_USE_NPX=1
) else (
    set MERMAID_USE_NPX=0
)

python render_diagrams.py

if %errorlevel% equ 0 (
    echo.
    echo Diagram rendering completed successfully!
    echo Check the 'diagrams' folder for rendered images
) else (
    echo.
    echo Error occurred during diagram rendering
    pause
    exit /b 1
)

echo.
echo Press any key to exit...
pause >nul