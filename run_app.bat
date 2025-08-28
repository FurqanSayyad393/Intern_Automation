@echo off
echo 🚀 Starting CodeCelix Intern Automation...
echo 📱 Opening Streamlit app in your browser...
echo 🔗 If browser doesn't open automatically, go to: http://localhost:8501
echo ⏹️  Press Ctrl+C to stop the server
echo.

REM Check if streamlit is installed
python -c "import streamlit" 2>nul
if errorlevel 1 (
    echo ❌ Streamlit not found. Installing requirements...
    pip install -r requirements.txt
)

REM Run the Streamlit app
streamlit run streamlit_app.py --server.port 8501 --server.address localhost --browser.gatherUsageStats false

pause 