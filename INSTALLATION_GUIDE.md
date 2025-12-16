# 📦 Installation Guide - Floward Calculator

## For Windows Users (Step-by-Step)

### ✅ Step 1: Install Python

1. **Download Python**
   - Go to: https://www.python.org/downloads/
   - Click the big yellow button "Download Python 3.x.x"
   - Save the file to your Downloads folder

2. **Install Python**
   - Double-click the downloaded file (python-3.x.x.exe)
   - **⚠️ IMPORTANT**: Check the box "Add Python to PATH"
   - Click "Install Now"
   - Wait for installation (2-3 minutes)
   - Click "Close" when done

3. **Verify Installation**
   - Press `Windows Key + R`
   - Type: `cmd` and press Enter
   - Type: `python --version` and press Enter
   - You should see: `Python 3.x.x`
   - ✅ If you see this, Python is installed correctly!
   - ❌ If not, reinstall Python and make sure to check "Add Python to PATH"

### ✅ Step 2: Install Calculator

1. **Download Calculator Files**
   - Download all files to a folder (e.g., `C:\FlowardCalculator`)
   - Make sure you have these files:
     - `app_streamlit.py`
     - `floward_policy.py`
     - `requirements.txt`
     - `run_calculator.bat`

2. **Install Required Packages**
   - Open Command Prompt (search "cmd" in Windows)
   - Navigate to your folder:
     ```
     cd C:\FlowardCalculator
     ```
   - Install packages:
     ```
     pip install -r requirements.txt
     ```
   - Wait for installation (1-2 minutes)
   - ✅ Done!

### ✅ Step 3: Run Calculator

**Option A: Easy Way (Double-click)**
- Double-click `run_calculator.bat`
- The calculator will open in your browser automatically!

**Option B: Command Line**
- Open Command Prompt
- Navigate to your folder:
  ```
  cd C:\FlowardCalculator
  ```
- Run:
  ```
  streamlit run app_streamlit.py
  ```
- The calculator will open at `http://localhost:8501`

### 🎉 Success!

If you see the calculator with the 🌸 Floward logo, you're all set!

## Troubleshooting

### Problem: "Python was not found"
**Solution:**
1. Reinstall Python from python.org
2. Make sure to check "Add Python to PATH"
3. Restart your computer
4. Try again

### Problem: "pip: command not found"
**Solution:**
1. Open Command Prompt as Administrator
2. Type: `python -m ensurepip --upgrade`
3. Try installing again

### Problem: "streamlit: command not found"
**Solution:**
1. Try: `python -m pip install streamlit`
2. Then run: `python -m streamlit run app_streamlit.py`

### Problem: Calculator opens but shows errors
**Solution:**
1. Make sure all files are in the same folder
2. Check internet connection (needed for currency conversion)
3. Reinstall packages: `pip install -r requirements.txt --upgrade`

### Problem: Currency conversion not working
**Solution:**
- This is okay! The calculator works without currency conversion
- Check your internet connection
- Try again in a few minutes
- The API might be temporarily down

## For Mac Users

### Step 1: Install Python
```bash
# Open Terminal
# Install Homebrew if not installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python3
```

### Step 2: Install Calculator
```bash
# Navigate to calculator folder
cd ~/FlowardCalculator

# Install packages
pip3 install -r requirements.txt
```

### Step 3: Run Calculator
```bash
streamlit run app_streamlit.py
```

## For Linux Users

### Step 1: Install Python
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3 python3-pip

# CentOS/RHEL
sudo yum install python3 python3-pip
```

### Step 2: Install Calculator
```bash
cd ~/FlowardCalculator
pip3 install -r requirements.txt
```

### Step 3: Run Calculator
```bash
streamlit run app_streamlit.py
```

## Network Deployment (For IT Teams)

### Option 1: Share on Local Network

1. Run the calculator:
   ```bash
   streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501
   ```

2. Find your IP address:
   - Windows: `ipconfig` → Look for "IPv4 Address"
   - Mac/Linux: `ifconfig` → Look for "inet"

3. Share this URL with team:
   ```
   http://YOUR_IP_ADDRESS:8501
   ```

### Option 2: Deploy to Streamlit Cloud (FREE)

1. Push code to GitHub
2. Go to: https://share.streamlit.io/
3. Sign in with GitHub
4. Click "New app"
5. Select your repository
6. Main file: `app_streamlit.py`
7. Click "Deploy"
8. Share the URL with your team!

**Benefits:**
- Always online
- No server needed
- Auto-updates from GitHub
- HTTPS enabled
- Free forever

## System Requirements

### Minimum Requirements
- **OS**: Windows 10, macOS 10.12+, or Linux
- **RAM**: 2 GB
- **Disk**: 500 MB free space
- **Internet**: Required for currency conversion
- **Browser**: Chrome, Firefox, Safari, or Edge (latest versions)

### Recommended
- **RAM**: 4 GB or more
- **Internet**: Stable connection for best experience
- **Screen**: 1366x768 or higher resolution

## Package Information

The calculator uses these Python packages:

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.31.0+ | Web application framework |
| requests | 2.31.0+ | API calls for currency conversion |
| pandas | 2.1.4+ | Data handling |
| python-dateutil | 2.8.2+ | Date/time calculations |

All packages are free and open-source.

## Security Notes

- ✅ No data is stored or sent to external servers
- ✅ All calculations happen on your computer/server
- ✅ Currency API is read-only (no API key needed)
- ✅ No login required (add authentication if needed)
- ✅ Works offline (except currency conversion)

## Getting Help

1. **Check this guide first** - Most issues are covered here
2. **Read FLOWARD_README.md** - Detailed documentation
3. **Read QUICK_START.md** - Usage examples
4. **Contact IT support** - For technical issues
5. **Ask Team Lead** - For policy questions

## Updates

To update the calculator to a new version:

1. Download new files
2. Replace old files (keep your custom changes)
3. Update packages:
   ```bash
   pip install -r requirements.txt --upgrade
   ```
4. Restart the calculator

---

**Need more help?** Contact your IT department or Team Lead.

**Ready to use?** See `QUICK_START.md` for usage examples!

