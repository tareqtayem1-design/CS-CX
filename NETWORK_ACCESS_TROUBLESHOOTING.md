# 🔧 Network Access Troubleshooting

## Problem: Agents Can't Access the Calculator

### ✅ **Solution Steps (Do in Order):**

---

## Step 1: Restart the Calculator

1. **Close the current terminal window** (or press Ctrl+C)
2. **Double-click**: `START_CALCULATOR.bat`
3. Wait for it to show: "You can now view your Streamlit app"
4. **Test on YOUR computer first**: Open `http://localhost:8501`
   - ✅ If it works → Go to Step 2
   - ❌ If it doesn't work → Fix the app first

---

## Step 2: Allow Through Windows Firewall

**This is the most common issue!**

1. **Right-click** `ALLOW_FIREWALL.bat`
2. Select **"Run as administrator"**
3. Click **"Yes"** to allow changes
4. Should say "SUCCESS! Firewall rule added"

**Or manually:**
1. Press `Win + R`
2. Type: `firewall.cpl`
3. Click "Advanced settings"
4. Click "Inbound Rules" → "New Rule"
5. Select "Port" → Next
6. TCP → Specific local ports: `8501` → Next
7. Allow the connection → Next
8. Check all (Domain, Private, Public) → Next
9. Name: "Floward Calculator" → Finish

---

## Step 3: Verify Your IP Address

Make sure you're sharing the correct IP:

1. Press `Win + R`
2. Type: `cmd`
3. Type: `ipconfig`
4. Look for **"IPv4 Address"** under your active network adapter
5. Should be something like: `192.168.40.54`

**Share with agents:**
```
http://YOUR_IP:8501
```

Example: `http://192.168.40.54:8501`

---

## Step 4: Test from Another Device

**On agent's computer:**
1. Make sure they're on the **same network** (same WiFi/LAN)
2. Open browser (Chrome, Edge, Firefox)
3. Go to: `http://192.168.40.54:8501`
4. Should see the pink Floward calculator!

---

## 🔍 **Still Not Working? Check These:**

### A) Is the Calculator Running?

On your computer, check terminal shows:
```
✓ You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
  Network URL: http://192.168.40.54:8501
```

### B) Are You on the Same Network?

Agents must be on:
- ✅ Same WiFi network
- ✅ Same company LAN
- ✅ Connected via VPN (if working remotely)

**NOT working if:**
- ❌ Agent is on different WiFi
- ❌ Agent is working from home without VPN
- ❌ Agent is on mobile data

### C) Check Windows Defender/Antivirus

Some antivirus software blocks network connections:

1. Open Windows Security
2. Go to "Firewall & network protection"
3. Click your active network
4. Make sure "Windows Defender Firewall" is ON
5. But check if it's blocking Streamlit

### D) Check Router/Network Settings

Some corporate networks block certain ports:
- Ask IT department to allow **port 8501**
- Or ask IT to whitelist your computer's IP

---

## 🚀 **Alternative Solutions:**

### If Company Network Blocks Access:

**Option 1: Use External URL (If Available)**

Your terminal shows:
```
External URL: http://92.253.93.204:8501
```

**Try sharing this with agents!**
- This is your public IP
- Might work if agents are outside your local network
- ⚠️ Only if your router allows port forwarding

**Option 2: Deploy to Cloud (Best Solution)**

Avoid network issues entirely:

1. **Deploy to Streamlit Cloud** (FREE)
   - Works from anywhere
   - No firewall issues
   - Always online
   - See `DEPLOY_GUIDE.md` for instructions

2. Takes 10 minutes
3. Get URL like: `https://floward-calculator.streamlit.app`
4. Share with everyone!

---

## 📞 **Get Help from IT Department:**

If nothing works, ask your IT department to:

1. **Allow port 8501** on your computer
2. **Add firewall exception** for Streamlit
3. **Set up VPN access** for remote agents
4. **Or deploy to company server**

Show them this file and they'll know what to do!

---

## ✅ **Quick Checklist:**

- [ ] Calculator is running (no errors in terminal)
- [ ] Works on your computer (`http://localhost:8501`)
- [ ] Firewall rule added (run `ALLOW_FIREWALL.bat` as admin)
- [ ] Shared correct IP address with agents
- [ ] Agents are on same network/VPN
- [ ] Tested from agent's device

---

## 🎯 **Most Common Fix:**

**99% of "no access" issues are Windows Firewall!**

**Solution:**
1. Right-click `ALLOW_FIREWALL.bat`
2. "Run as administrator"
3. Done! ✅

---

**Need more help?** Contact your IT support team!





