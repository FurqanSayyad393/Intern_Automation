#!/usr/bin/env python3
"""
CodeCelix Intern Automation - Streamlit Runner
This script runs the Streamlit application with proper configuration.
"""

import subprocess
import sys
import os

def main():
    print("🚀 Starting CodeCelix Intern Automation...")
    print("📱 Opening Streamlit app in your browser...")
    print("🔗 If browser doesn't open automatically, go to: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop the server")
    print("-" * 50)
    
    try:
        # Check if streamlit_app.py exists
        if not os.path.exists("streamlit_app.py"):
            print("❌ Error: streamlit_app.py not found!")
            print("💡 Make sure the file exists in the current directory")
            return
        
        # Run streamlit app
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost",
            "--browser.gatherUsageStats", "false"
        ])
    except KeyboardInterrupt:
        print("\n👋 Streamlit app stopped. Goodbye!")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")
        print("💡 Make sure you have installed all requirements:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main() 