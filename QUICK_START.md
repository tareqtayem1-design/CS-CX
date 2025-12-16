# 🚀 Quick Start Guide - Floward Calculator

## Super Simple Installation (Windows)

### Step 1: Install Python
1. Download Python from: https://www.python.org/downloads/
2. **IMPORTANT**: Check "Add Python to PATH" during installation
3. Click "Install Now"

### Step 2: Install the Calculator
1. Open Command Prompt (search "cmd" in Windows)
2. Navigate to the project folder:
   ```
   cd C:\Projects
   ```
3. Install required packages:
   ```
   pip install -r requirements.txt
   ```

### Step 3: Run the Calculator
In the same Command Prompt, type:
```
streamlit run app_streamlit.py
```

The calculator will open automatically in your browser! 🎉

## Usage Examples

### Example 1: Customer wants to cancel 2 days before delivery
1. Select "🚫 Cancellation Refund"
2. Enter order total: 150 SAR
3. Set delivery date: 2 days from now
4. Status: "Confirmed"
5. Click "Calculate Refund"
6. **Result**: Full refund (150 SAR) as credit

### Example 2: Order delayed by 3 hours
1. Select "⏰ Delay Compensation"
2. Enter order total: 200 AED
3. Enter delay: 3 hours
4. Customer wants order: Yes
5. Click "Calculate Compensation"
6. **Result**: 40 AED (20%) credit after delivery

### Example 3: Broken vase received
1. Select "🎁 Product Issue Compensation"
2. Category: "Vase"
3. Issue: "Broken vase"
4. Item value: 80 QAR
5. Click "Calculate Compensation"
6. **Result**: Replacement offered, or full refund if refused

## Common Issues & Solutions

### "pip is not recognized"
- Reinstall Python and check "Add Python to PATH"

### "streamlit: command not found"
- Try: `python -m streamlit run app_streamlit.py`

### Currency conversion not working
- Check your internet connection
- The calculator still works, just without conversion

## Need Help?
- Read the full guide: `FLOWARD_README.md`
- Contact IT support
- Ask your Team Lead

---

**That's it! You're ready to use the calculator.** 🌸

