# CodeCelix Intern Automation - PowerShell Runner
Write-Host "🚀 Starting CodeCelix Intern Automation..." -ForegroundColor Green
Write-Host "📱 Opening Streamlit app in your browser..." -ForegroundColor Cyan
Write-Host "🔗 If browser doesn't open automatically, go to: http://localhost:8501" -ForegroundColor Yellow
Write-Host "⏹️  Press Ctrl+C to stop the server" -ForegroundColor Red
Write-Host ""

# Check if streamlit is installed
try {
    python -c "import streamlit" 2>$null
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Streamlit not found. Installing requirements..." -ForegroundColor Red
        pip install -r requirements.txt
    }
} catch {
    Write-Host "❌ Error checking Streamlit installation" -ForegroundColor Red
    exit 1
}

# Check if streamlit_app.py exists
if (-not (Test-Path "streamlit_app.py")) {
    Write-Host "❌ Error: streamlit_app.py not found!" -ForegroundColor Red
    Write-Host "💡 Make sure the file exists in the current directory" -ForegroundColor Yellow
    exit 1
}

# Run the Streamlit app
try {
    streamlit run streamlit_app.py --server.port 8501 --server.address localhost --browser.gatherUsageStats false
} catch {
    Write-Host "❌ Error running Streamlit: $_" -ForegroundColor Red
    Write-Host "💡 Make sure you have installed all requirements:" -ForegroundColor Yellow
    Write-Host "   pip install -r requirements.txt" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "👋 Streamlit app stopped. Goodbye!" -ForegroundColor Green 