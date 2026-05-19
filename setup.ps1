# Zero Trust Network Simulator - PowerShell Setup Script
# Run this script to set up and verify the project

Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host "Zero Trust Network Simulator - Setup Script" -ForegroundColor Green
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "Checking Python version..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
Write-Host "  $pythonVersion" -ForegroundColor White

if ($LASTEXITCODE -ne 0) {
    Write-Host "  ERROR: Python not found. Please install Python 3.9 or higher." -ForegroundColor Red
    exit 1
}

# Check if virtual environment exists
Write-Host ""
Write-Host "Checking virtual environment..." -ForegroundColor Yellow

if (Test-Path "venv") {
    Write-Host "  Virtual environment found." -ForegroundColor Green
} else {
    Write-Host "  Creating virtual environment..." -ForegroundColor White
    python -m venv venv
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  Virtual environment created successfully." -ForegroundColor Green
    } else {
        Write-Host "  ERROR: Failed to create virtual environment." -ForegroundColor Red
        exit 1
    }
}

# Activate virtual environment
Write-Host ""
Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"

if ($LASTEXITCODE -eq 0) {
    Write-Host "  Virtual environment activated." -ForegroundColor Green
} else {
    Write-Host "  WARNING: Could not activate virtual environment automatically." -ForegroundColor Yellow
    Write-Host "  Please run: .\venv\Scripts\Activate.ps1" -ForegroundColor Yellow
}

# Install dependencies
Write-Host ""
Write-Host "Installing dependencies..." -ForegroundColor Yellow
pip install -r requirements.txt --quiet

if ($LASTEXITCODE -eq 0) {
    Write-Host "  Dependencies installed successfully." -ForegroundColor Green
} else {
    Write-Host "  ERROR: Failed to install dependencies." -ForegroundColor Red
    exit 1
}

# Initialize database
Write-Host ""
Write-Host "Initializing database..." -ForegroundColor Yellow
python -c "from database.database import init_db; init_db()"

if ($LASTEXITCODE -eq 0) {
    Write-Host "  Database initialized successfully." -ForegroundColor Green
} else {
    Write-Host "  ERROR: Failed to initialize database." -ForegroundColor Red
    exit 1
}

# Create logs directory
Write-Host ""
Write-Host "Creating logs directory..." -ForegroundColor Yellow
if (-not (Test-Path "logs")) {
    New-Item -ItemType Directory -Path "logs" | Out-Null
    Write-Host "  Logs directory created." -ForegroundColor Green
} else {
    Write-Host "  Logs directory already exists." -ForegroundColor Green
}

# Run verification
Write-Host ""
Write-Host "Running verification tests..." -ForegroundColor Yellow
python verify_installation.py

# Display next steps
Write-Host ""
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Green
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
Write-Host ""
Write-Host "Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Run tests:          python run_tests.py" -ForegroundColor White
Write-Host "  2. Start services:     python start_services.py" -ForegroundColor White
Write-Host "  3. Run simulator:      python app.py" -ForegroundColor White
Write-Host ""
Write-Host "Documentation:" -ForegroundColor Yellow
Write-Host "  - Quick Start:         QUICKSTART.md" -ForegroundColor White
Write-Host "  - Architecture:        ARCHITECTURE.md" -ForegroundColor White
Write-Host "  - Full Documentation:  README.md" -ForegroundColor White
Write-Host ""
Write-Host "=" -NoNewline -ForegroundColor Cyan
Write-Host ("=" * 69) -ForegroundColor Cyan
