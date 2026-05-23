@echo off
echo ============================================================
echo   Palestine Essay Multi-Agent - Project Setup
echo ============================================================
echo.

echo [1/4] Checking Python installation...
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)
python --version
echo Python found.
echo.

echo [2/4] Checking Ollama installation...
ollama --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Ollama not found. Please install it from https://ollama.com
    pause
    exit /b 1
)
echo Ollama found.
echo.

echo [3/4] Setting up virtual environment and installing dependencies...
if exist multiAgentVenv (
    echo Virtual environment already exists, skipping creation.
) else (
    python -m venv multiAgentVenv
    if %errorlevel% neq 0 (
        echo ERROR: Failed to create virtual environment.
        pause
        exit /b 1
    )
    echo Virtual environment created.
)
multiAgentVenv\Scripts\python.exe -m pip install --upgrade pip
multiAgentVenv\Scripts\python.exe -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ERROR: Failed to install dependencies.
    pause
    exit /b 1
)
echo Dependencies installed.
echo.

echo [4/4] Pulling Mistral model via Ollama...
ollama pull mistral
if %errorlevel% neq 0 (
    echo ERROR: Failed to pull Mistral model. Make sure Ollama is running.
    pause
    exit /b 1
)
echo Mistral model ready.
echo.

echo ============================================================
echo   Setup complete! To run:
echo   1. multiAgentVenv\Scripts\activate
echo   2. python agent.py
echo ============================================================
pause