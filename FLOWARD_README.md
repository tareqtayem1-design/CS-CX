# 🌸 Floward Refund & Compensation Calculator

A comprehensive Streamlit application to calculate refunds and compensations based on Floward's complete policy.

## ✨ Features

### 🚫 Cancellation Refund Calculator
- **24+ hours before delivery**: Full refund as credit
- **Within 24 hours**: Wallet refund (with edible item handling)
- **Order status-based**: Different percentages for Preparing/Ready/Picked/Delivering
- **Preserved flowers**: Special handling
- **Pre-ordered edibles**: Excluded from refunds (cakes/cupcakes)

### ⏰ Delay Compensation Calculator
- **Slight delay** (< 2 hours): 10-50% compensation
- **Minor delay** (2-4 hours): 20% compensation
- **Major delay** (4+ hours): 50% compensation
- **One day delay**: Full refund to wallet
- **Express delivery delays**: Special handling with delivery fee differences

### 🎁 Product Issue Compensation
Comprehensive handling for:
- **Flowers**: Wrong arrangement, quality issues, damaged flowers
- **Vases**: Broken, scratched, missing, no water, muddy water
- **Wrapping**: Different or torn wrapping
- **Cards**: Minor issues (typo/QR) or major issues (wrong/missing)
- **Ribbons/Tags**: Missing or torn
- **Balloons**: Missing or damaged
- **Driver Behavior**: Minor or major issues
- **Edible Items**: Damaged, missing, or different items
- **Gifts/Brands**: Missing, damaged, wrong, or low quality
- **Lilies**: Unbloomed lilies (with/without disclaimer)
- **Other**: Product unavailable, duplicate payment, wrong city

### 💱 Currency Conversion
- **Free API Integration**: Uses ExchangeRate-API (1,500 free requests/month)
- **Supported Currencies**: SAR, AED, QAR, KWD, BHD, OMR, USD, EUR, GBP
- **Real-time rates**: Cached for 1 hour to minimize API calls
- **Fallback API**: Automatic fallback if primary API fails

## 🚀 Quick Start

### Installation

1. **Install Python** (version 3.8 or higher)
   - Download from [python.org](https://www.python.org/downloads/)
   - During installation, check "Add Python to PATH"

2. **Install Required Packages**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

Simply run:
```bash
streamlit run app_streamlit.py
```

The app will automatically open in your default browser at `http://localhost:8501`

## 📖 User Guide

### Scenario 1: Cancellation Refund

1. Select "🚫 Cancellation Refund" from the sidebar
2. Fill in order details:
   - Currency
   - Order amounts (total, flowers, brands, edibles)
   - Delivery fee
3. Set timing:
   - Scheduled delivery date/time
   - Order placement date/time
4. Select order status
5. Check special conditions:
   - Pre-ordered edibles (cakes/cupcakes)
   - Preserved flowers
6. Click "Calculate Refund"

**Result shows:**
- Refund amount
- Refund type (Credit/Wallet/Bank)
- Detailed explanation
- Option to convert to other currencies

### Scenario 2: Delay Compensation

1. Select "⏰ Delay Compensation" from the sidebar
2. Enter order total and currency
3. Indicate if it's express delivery
4. Enter delay information:
   - Hours of delay
   - Or check "Delayed to Next Day"
5. Select if customer wants the order
6. Click "Calculate Compensation"

**Result shows:**
- Compensation amount
- Compensation type
- Policy explanation
- Currency conversion option

### Scenario 3: Product Issue Compensation

1. Select "🎁 Product Issue Compensation" from the sidebar
2. Choose issue category (Flowers, Vase, Card, etc.)
3. Select specific issue type
4. Enter amounts:
   - Item value
   - Total order value
5. Add additional details (severity, disclaimer status)
6. Click "Calculate Compensation"

**Result shows:**
- Compensation amount
- Resolution options (in order of priority)
- Policy details
- Currency conversion option

### Scenario 4: Currency Converter

1. Select "💱 Currency Converter" from the sidebar
2. Enter amount
3. Select "From" currency
4. Select "To" currency
5. Click "Convert Currency"

**Optional:** Show quick conversion table for common amounts

## 🎯 Policy Highlights

### Refund Types
- **Credit**: Floward wallet credit (can permit bank refund if customer refuses)
- **Wallet**: Wallet credit only
- **Bank**: Direct bank refund

### Key Rules
- Always offer replacement first for product issues
- If customer accepts replacement but unsatisfied, add 20% bad experience compensation
- If customer refuses replacement, offer full refund
- Never escalate compensation without following the order (don't jump from 20% to 50%)
- Driver behavior issues must be raised to Operations team
- Card issues have fixed compensation amounts per currency

### Time Calculations
- **Hours before delivery**: Positive number = future, negative = past
- **Hours since order**: Always positive
- **Delay hours**: Measured from END of delivery time slot

## 💻 Technical Details

### Free APIs Used

**Primary: ExchangeRate-API**
- URL: `https://api.exchangerate-api.com/v4/latest/`
- No API key required
- 1,500 requests/month free
- Updates daily

**Fallback: Open Exchange Rate API**
- URL: `https://open.er-api.com/v6/latest/`
- No API key required
- Backup in case primary fails

### Caching Strategy
- Exchange rates cached for 1 hour
- Minimizes API calls
- Automatic refresh when expired

### File Structure
```
floward-calculator/
│
├── app_streamlit.py       # Main Streamlit application
├── floward_policy.py      # Policy logic implementation
├── requirements.txt       # Python dependencies
├── FLOWARD_README.md     # This file
└── (HTML files)          # Basic HTML version (optional)
```

## 🔧 Customization

### Modifying Policy Rules

Edit `floward_policy.py` to change policy rules:

```python
# Example: Change card compensation amounts
CARD_COMPENSATION = {
    'SAR': 40,  # Saudi Riyal
    'KWD': 3,   # Kuwaiti Dinar
    # Add more currencies...
}

# Example: Modify refund percentages in the calculate functions
```

### Adding New Issue Types

1. Add to `issue_types` dictionary in `app_streamlit.py`
2. Add handling logic in `calculate_product_issue_compensation()` in `floward_policy.py`

### Changing UI Theme

Modify the CSS in the `st.markdown()` section at the top of `app_streamlit.py`:

```python
st.markdown("""
<style>
    .main-header {
        color: #YOUR_COLOR;  # Change colors
    }
    # ... more styles
</style>
""", unsafe_allow_html=True)
```

## 🌐 Deployment Options

### Option 1: Streamlit Cloud (Recommended - FREE)

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io/)
3. Connect your GitHub repository
4. Deploy!

**Benefits:**
- Free hosting
- Automatic updates when you push to GitHub
- HTTPS enabled
- No server management

### Option 2: Local Network Deployment

For use within your company network:

```bash
streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501
```

Access from other computers using: `http://YOUR_IP_ADDRESS:8501`

### Option 3: Heroku (FREE)

1. Create `Procfile`:
   ```
   web: streamlit run app_streamlit.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. Deploy to Heroku

### Option 4: Docker

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["streamlit", "run", "app_streamlit.py"]
```

## 📱 Mobile Support

The application is fully responsive and works on:
- ✅ Desktop browsers
- ✅ Tablets
- ✅ Mobile phones

## 🐛 Troubleshooting

### Currency conversion not working
- Check internet connection
- API might be temporarily down, wait a few minutes
- Fallback API will be tried automatically

### App won't start
```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt

# Clear Streamlit cache
streamlit cache clear

# Run with verbose output
streamlit run app_streamlit.py --logger.level=debug
```

### Wrong calculations
- Verify input values are correct
- Check order status matches reality
- Ensure dates/times are set properly
- Review policy rules in `floward_policy.py`

## 📞 Support

For policy questions:
- Consult with Team Lead
- Check Operations team for complex cases
- Review official Floward policy document

For technical issues:
- Check console output (F12 in browser)
- Verify all inputs are filled correctly
- Restart the application

## 🔐 Security Notes

- No sensitive data is stored
- All calculations happen locally
- Currency API calls are read-only
- No database required
- No authentication needed (add if required for production)

## 📊 Performance

- **Load time**: < 2 seconds
- **Calculation time**: Instant
- **Currency conversion**: < 1 second (with cache)
- **Concurrent users**: Unlimited (depends on hosting)

## 🎓 Training Guide

### For Customer Service Representatives

1. **Start with scenario selection** - Know what the customer issue is
2. **Gather all required information** before calculating
3. **Follow the resolution options in order** - Don't skip steps
4. **Use the explanation** to communicate with customer
5. **Document the case** with the calculated amount
6. **Get approval** when policy says "Can permit bank refund"

### For Team Leads

1. **Review calculations** before approving bank refunds
2. **Use the tool for consistency** - Same inputs = same outputs
3. **Train new agents** using the tool's explanations
4. **Modify policy rules** in code when policy changes
5. **Monitor edge cases** and update logic as needed

## 📈 Future Enhancements

Potential features to add:
- [ ] Export calculations to PDF
- [ ] Email results to customer
- [ ] Case history/database
- [ ] Multi-language support (Arabic, English)
- [ ] Batch processing for multiple orders
- [ ] Analytics dashboard for CS managers
- [ ] Integration with order management system
- [ ] Automated approval workflows

## 📄 License

Internal use only - Floward Customer Service Team

## 🙏 Credits

- Built with [Streamlit](https://streamlit.io/)
- Currency data from [ExchangeRate-API](https://www.exchangerate-api.com/)
- Policy based on official Floward documentation

---

**Version:** 1.0  
**Last Updated:** October 2025  
**Maintained by:** Floward Tech Team

For questions or updates, contact your IT department.

