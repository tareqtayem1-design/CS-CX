# 🐍 How to Install Python for Floward Calculator

## Problem
When you try to run the calculator, you see:
- Nothing happens, or
- "Python was not found" error, or
- Window closes immediately

## Solution: Install Python (5 minutes)

### Step 1: Download Python

1. **Click this link**: https://www.python.org/downloads/
2. Click the **big yellow button** that says "Download Python 3.x.x"
3. Save the file (it will go to your Downloads folder)
4. File name will be something like: `python-3.12.0-amd64.exe`

### Step 2: Install Python (IMPORTANT!)

1. **Double-click** the downloaded file
2. ⚠️ **VERY IMPORTANT**: Check the box that says **"Add Python to PATH"**
   ```
   [✓] Add Python to PATH  ← CHECK THIS BOX!
   ```
3. Click **"Install Now"**
4. Wait 2-3 minutes for installation
5. When done, click **"Close"**

### Step 3: Verify Installation

1. Press `Windows Key + R`
2. Type: `cmd` and press Enter
3. In the black window, type: `python --version`
4. Press Enter

**You should see**: `Python 3.12.0` (or similar)
✅ If you see this, Python is installed correctly!

### Step 4: Install Calculator Packages

In the same black window (Command Prompt):
```
cd C:\Projects
pip install -r requirements.txt
```

Wait 1-2 minutes while packages install.

### Step 5: Run the Calculator

Now double-click `run_calculator.bat` again!

The calculator should open in your browser! 🎉

---

## Still Not Working?

### If you see "python: command not found"
- You forgot to check "Add Python to PATH"
- **Solution**: Uninstall Python and reinstall, making sure to check that box

### If you see "pip: command not found"
Run this in Command Prompt:
```
python -m ensurepip --upgrade
```

### If packages won't install
Make sure you're connected to the internet, then try:
```
python -m pip install streamlit requests pandas python-dateutil
```

### If calculator still won't open
Run it manually:
```
cd C:\Projects
python -m streamlit run app_streamlit.py
```

---

## Quick Video Guide

Can't follow written instructions? Search YouTube for:
"How to install Python on Windows 10"

---

## Need More Help?

Contact your IT Support team and show them this document.

---

**Once Python is installed, the calculator will work perfectly!** 🌸

