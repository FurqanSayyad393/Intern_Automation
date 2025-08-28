# 🚀 CodeCelix Intern Automation System

A modern Streamlit-based interface for managing intern shortlisting and automation processes.

## ✨ Features

- **📥 Gmail Integration**: Download CV attachments from Gmail
- **📄 Resume Analysis**: Automatically analyze PDF/DOCX resumes and detect domains
- **💬 WhatsApp Tools**: Send interview messages and shortlist notifications
- **📧 Email Tools**: Send admin notifications
- **📊 Dashboard**: Real-time status monitoring and metrics
- **📁 File Management**: View and manage downloaded files

## 🛠️ Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Google API Setup (for Gmail functionality)

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable the Gmail API
4. Create OAuth 2.0 credentials
5. Download the credentials file and rename it to `credentials.json`
6. Place `credentials.json` in the project folder

### 3. Run the Application

#### Option 1: Using the Python runner script (Recommended)
```bash
python run_streamlit.py
```

#### Option 2: Using the batch file (Windows)
```bash
run_app.bat
```

#### Option 3: Using the PowerShell script (Windows)
```powershell
.\run_app.ps1
```

#### Option 4: Direct Streamlit command
```bash
streamlit run streamlit_app.py
```

The app will open automatically in your browser at `http://localhost:8501`

## 📱 How to Use

### 🏠 Dashboard
- View system status and metrics
- Quick access to main functions
- Real-time status updates

### 📧 Gmail Automation
- Check Google API credentials
- Download CV attachments from unread emails
- Configure file type filters and email filters
- Enable auto-sync functionality

### 📁 File Management
- View downloaded files with details
- Clear all files or export file list
- Refresh file list
- File size and date information

### 📊 Logs
- View system logs
- Clear logs or export them
- Monitor automation activities

### ⚙️ Settings
- Configure Gmail API settings
- Adjust application settings
- Theme and notification preferences

## 🔧 File Structure

```
CodeCelixInternAutomation/
├── streamlit_app.py          # Main Streamlit application
├── run_streamlit.py          # Python runner script
├── run_app.bat              # Windows batch runner
├── run_app.ps1              # PowerShell runner
├── test_streamlit.py         # Simple test file
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── gmail_reader.py          # Gmail API integration
├── intern_log.csv          # Intern data log
├── token.json              # Google API token
├── credentials.json        # Google API credentials (you need to add this)
└── downloads/              # Downloaded CV files
```

## 🚨 Troubleshooting

### Common Issues

1. **Missing credentials.json**
   - Download from Google Cloud Console
   - Place in project folder

2. **Module not found errors**
   - Run: `pip install -r requirements.txt`

3. **Gmail API errors**
   - Check if credentials.json is valid
   - Ensure Gmail API is enabled in Google Cloud Console

4. **Streamlit not starting**
   - Check if port 8501 is available
   - Try: `streamlit run streamlit_app.py --server.port 8502`

5. **Permission errors on Windows**
   - Run PowerShell as Administrator
   - Or use the batch file instead

## 🧪 Testing

To test if Streamlit is working correctly:

```bash
streamlit run test_streamlit.py
```

This will open a simple test page to verify the installation.

## 📞 Support

For issues or questions, contact the development team.

## 🔄 Migration from Tkinter

This Streamlit app replaces the original tkinter interface with:
- ✅ Modern web-based UI
- ✅ Better user experience
- ✅ Real-time status updates
- ✅ Responsive design
- ✅ All original functionality preserved

---

**Built with ❤️ for CodeCelix Intern Automation** 