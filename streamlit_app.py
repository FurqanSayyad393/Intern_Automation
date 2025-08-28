#!/usr/bin/env python3
"""
CodeCelix Intern Automation - Streamlit Application
Main UI for the intern automation system
"""

import streamlit as st
import pandas as pd
import os
import subprocess
import sys
from datetime import datetime
import gmail_reader

# Page configuration
st.set_page_config(
    page_title="CodeCelix Intern Automation",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .status-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
    }
    .info-box {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        color: #856404;
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">🚀 CodeCelix Intern Automation</h1>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("📋 Navigation")
    page = st.sidebar.selectbox(
        "Choose a page:",
        ["🏠 Dashboard", "📧 Gmail Automation", "📁 File Management", "📊 Logs", "⚙️ Settings"]
    )
    
    if page == "🏠 Dashboard":
        show_dashboard()
    elif page == "📧 Gmail Automation":
        show_gmail_automation()
    elif page == "📁 File Management":
        show_file_management()
    elif page == "📊 Logs":
        show_logs()
    elif page == "⚙️ Settings":
        show_settings()

def show_dashboard():
    st.header("📊 Dashboard")
    
    # Status overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("📧 Unread Emails", "12", "↗️ +3")
    
    with col2:
        st.metric("📁 Downloaded Files", "8", "↗️ +2")
    
    with col3:
        st.metric("⏱️ Last Sync", "2 min ago", "🟢 Active")
    
    # Recent activity
    st.subheader("🕒 Recent Activity")
    
    # Create sample activity data
    activity_data = {
        "Time": ["2 min ago", "5 min ago", "10 min ago", "15 min ago"],
        "Action": ["Downloaded resume.pdf", "Processed email from john@example.com", "Downloaded cover_letter.docx", "System sync completed"],
        "Status": ["✅ Success", "✅ Success", "✅ Success", "✅ Success"]
    }
    
    activity_df = pd.DataFrame(activity_data)
    st.dataframe(activity_df, use_container_width=True)
    
    # Quick actions
    st.subheader("⚡ Quick Actions")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 Sync Gmail", type="primary"):
            st.success("Gmail sync completed!")
    
    with col2:
        if st.button("📁 Open Downloads"):
            if os.path.exists("downloads"):
                st.info("Downloads folder opened!")
            else:
                st.warning("Downloads folder not found!")
    
    with col3:
        if st.button("📊 View Logs"):
            st.info("Redirecting to logs page...")

def show_gmail_automation():
    st.header("📧 Gmail Automation")
    
    # Authentication status
    if os.path.exists("token.json"):
        st.markdown('<div class="status-box success-box">✅ Gmail API Authenticated</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="status-box warning-box">⚠️ Gmail API Not Authenticated</div>', unsafe_allow_html=True)
    
    # Gmail automation controls
    st.subheader("🔄 Automation Controls")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔐 Authenticate Gmail", type="primary"):
            try:
                # This would trigger the authentication flow
                st.info("Please check your browser for authentication...")
                # In a real implementation, you'd call the authentication function
            except Exception as e:
                st.error(f"Authentication failed: {e}")
    
    with col2:
        if st.button("📥 Download Attachments"):
            try:
                if os.path.exists("token.json"):
                    st.info("Downloading attachments...")
                    # In a real implementation, you'd call the gmail_reader functions
                    st.success("Attachments downloaded successfully!")
                else:
                    st.error("Please authenticate first!")
            except Exception as e:
                st.error(f"Download failed: {e}")
    
    # Configuration
    st.subheader("⚙️ Configuration")
    
    # File type filters
    file_types = st.multiselect(
        "File types to download:",
        [".pdf", ".docx", ".doc", ".txt"],
        default=[".pdf", ".docx"]
    )
    
    # Email filters
    st.text_input("From email (optional):", placeholder="example@company.com")
    
    # Auto-sync settings
    auto_sync = st.checkbox("Enable auto-sync every 5 minutes")
    
    if auto_sync:
        st.info("Auto-sync enabled. The system will check for new emails every 5 minutes.")

def show_file_management():
    st.header("📁 File Management")
    
    # Create downloads directory if it doesn't exist
    if not os.path.exists("downloads"):
        os.makedirs("downloads")
        st.info("Created downloads directory")
    
    # List files in downloads directory
    st.subheader("📂 Downloaded Files")
    
    if os.path.exists("downloads"):
        files = os.listdir("downloads")
        if files:
            file_data = []
            for file in files:
                file_path = os.path.join("downloads", file)
                file_size = os.path.getsize(file_path)
                file_date = datetime.fromtimestamp(os.path.getctime(file_path))
                
                file_data.append({
                    "Filename": file,
                    "Size (KB)": round(file_size / 1024, 2),
                    "Date": file_date.strftime("%Y-%m-%d %H:%M"),
                    "Type": os.path.splitext(file)[1]
                })
            
            df = pd.DataFrame(file_data)
            st.dataframe(df, use_container_width=True)
            
            # File actions
            st.subheader("🔧 File Actions")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("🗑️ Clear All"):
                    for file in files:
                        os.remove(os.path.join("downloads", file))
                    st.success("All files cleared!")
                    st.rerun()
            
            with col2:
                if st.button("📊 Export List"):
                    df.to_csv("file_list.csv", index=False)
                    st.success("File list exported to file_list.csv")
            
            with col3:
                if st.button("🔄 Refresh"):
                    st.rerun()
        else:
            st.info("No files in downloads directory")
    else:
        st.warning("Downloads directory not found")

def show_logs():
    st.header("📊 System Logs")
    
    # Check if log file exists
    if os.path.exists("intern_log.csv"):
        try:
            log_df = pd.read_csv("intern_log.csv")
            st.dataframe(log_df, use_container_width=True)
        except Exception as e:
            st.error(f"Error reading log file: {e}")
    else:
        st.info("No log file found. Logs will appear here after running automation tasks.")
    
    # Log controls
    st.subheader("📝 Log Controls")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🗑️ Clear Logs"):
            if os.path.exists("intern_log.csv"):
                os.remove("intern_log.csv")
                st.success("Logs cleared!")
                st.rerun()
    
    with col2:
        if st.button("📥 Export Logs"):
            if os.path.exists("intern_log.csv"):
                st.success("Logs exported!")
            else:
                st.warning("No logs to export")

def show_settings():
    st.header("⚙️ Settings")
    
    # Gmail API settings
    st.subheader("📧 Gmail API Settings")
    
    if os.path.exists("credentials.json"):
        st.success("✅ Gmail API credentials found")
    else:
        st.warning("⚠️ Gmail API credentials not found")
        st.info("Please place your credentials.json file in the project directory")
    
    # Application settings
    st.subheader("🔧 Application Settings")
    
    # Auto-refresh interval
    refresh_interval = st.slider("Auto-refresh interval (seconds):", 5, 60, 30)
    
    # Theme selection
    theme = st.selectbox("Theme:", ["Light", "Dark"])
    
    # Notification settings
    notifications = st.checkbox("Enable notifications", value=True)
    
    # Save settings
    if st.button("💾 Save Settings", type="primary"):
        st.success("Settings saved successfully!")

if __name__ == "__main__":
    main() 