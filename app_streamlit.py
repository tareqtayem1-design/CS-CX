"""
Floward Refund & Compensation Calculator
Streamlit Application
"""
import streamlit as st
import requests
from datetime import datetime, timedelta
from floward_policy import FlowardPolicy

# Page configuration
st.set_page_config(
    page_title="Floward Refund Calculator",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF69B4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        text-align: center;
        color: #666;
        margin-bottom: 2rem;
    }
    .result-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .result-amount {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
    }
    .explanation-box {
        background: #f0f8ff;
        padding: 1.5rem;
        border-left: 4px solid #4682b4;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .options-box {
        background: #fff3cd;
        padding: 1.5rem;
        border-left: 4px solid #ffc107;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-size: 1.2rem;
        padding: 0.75rem 2rem;
        border-radius: 10px;
        border: none;
        width: 100%;
    }
    .stButton>button:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🌸 Floward Refund Calculator</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Calculate refunds and compensation based on Floward policy</p>', unsafe_allow_html=True)

# Sidebar for scenario selection
st.sidebar.title("📋 Select Scenario")
scenario = st.sidebar.radio(
    "What are you calculating?",
    ["🚫 Cancellation Refund", "⏰ Delay Compensation", "🎁 Product Issue Compensation", "💱 Currency Converter"]
)

# Initialize session state for currency rates
if 'exchange_rates' not in st.session_state:
    st.session_state.exchange_rates = None
if 'last_fetch' not in st.session_state:
    st.session_state.last_fetch = None

def get_exchange_rates(base_currency='USD'):
    """Fetch exchange rates from free API with caching"""
    try:
        # Check cache (1 hour validity)
        if st.session_state.exchange_rates and st.session_state.last_fetch:
            if datetime.now() - st.session_state.last_fetch < timedelta(hours=1):
                return st.session_state.exchange_rates
        
        # Fetch fresh rates
        response = requests.get(f'https://api.exchangerate-api.com/v4/latest/{base_currency}', timeout=5)
        if response.status_code == 200:
            data = response.json()
            st.session_state.exchange_rates = data['rates']
            st.session_state.last_fetch = datetime.now()
            return data['rates']
    except:
        # Fallback API
        try:
            response = requests.get(f'https://open.er-api.com/v6/latest/{base_currency}', timeout=5)
            if response.status_code == 200:
                data = response.json()
                if data.get('result') == 'success':
                    st.session_state.exchange_rates = data['rates']
                    st.session_state.last_fetch = datetime.now()
                    return data['rates']
        except:
            pass
    
    return None

def convert_currency(amount, from_curr, to_curr):
    """Convert currency using cached rates"""
    if from_curr == to_curr:
        return amount
    
    rates = get_exchange_rates(from_curr)
    if rates and to_curr in rates:
        return amount * rates[to_curr]
    return None

def format_currency(amount, currency):
    """Format currency with proper symbol"""
    symbols = {
        'SAR': 'SAR ', 'KWD': 'KWD ', 'AED': 'AED ',
        'QAR': 'QAR ', 'BHD': 'BD ', 'OMR': 'OMR ',
        'USD': '$', 'EUR': '€', 'GBP': '£'
    }
    symbol = symbols.get(currency, currency + ' ')
    if currency in ['USD', 'EUR', 'GBP']:
        return f"{symbol}{amount:.2f}"
    return f"{symbol}{amount:.2f}"

# ==================== CANCELLATION REFUND ====================
if scenario == "🚫 Cancellation Refund":
    st.header("🚫 Order Cancellation Refund Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Order Details")
        
        currency = st.selectbox("Currency", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR'], index=0)
        
        order_total = st.number_input("Total Order Amount", min_value=0.0, value=100.0, step=1.0)
        
        flowers_amount = st.number_input("Flowers Amount", min_value=0.0, value=50.0, step=1.0)
        brands_amount = st.number_input("Brands/Gifts Amount", min_value=0.0, value=30.0, step=1.0)
        edible_amount = st.number_input("Edible Items Amount", min_value=0.0, value=20.0, step=1.0)
        delivery_fee = st.number_input("Delivery Fee", min_value=0.0, value=10.0, step=1.0)
        
        has_preordered_edibles = st.checkbox("Has Pre-ordered Edibles (cakes/cupcakes)")
        is_preserved_flowers = st.checkbox("Is Preserved/Permanent Flowers Order")
    
    with col2:
        st.subheader("Timing & Status")
        
        order_status = st.selectbox(
            "Order Status",
            ['Pending', 'Confirmed', 'Preparing', 'Ready', 'Picked', 'Delivering', 'Failed Delivery', 'Returned']
        )
        
        # Calculate hours before delivery
        delivery_date = st.date_input("Scheduled Delivery Date", datetime.now())
        delivery_time = st.time_input("Scheduled Delivery Time", datetime.now().time())
        delivery_datetime = datetime.combine(delivery_date, delivery_time)
        hours_before_delivery = (delivery_datetime - datetime.now()).total_seconds() / 3600
        
        st.info(f"⏰ Hours until delivery: {hours_before_delivery:.1f}")
        
        # Hours since order placed
        order_date = st.date_input("Order Placed Date", datetime.now())
        order_time = st.time_input("Order Placed Time", datetime.now().time())
        order_datetime = datetime.combine(order_date, order_time)
        hours_since_order = (datetime.now() - order_datetime).total_seconds() / 3600
        
        st.info(f"📅 Hours since order: {hours_since_order:.1f}")
    
    if st.button("Calculate Refund", key="calc_cancel"):
        data = {
            'order_total': order_total,
            'flowers_amount': flowers_amount,
            'brands_amount': brands_amount,
            'edible_amount': edible_amount,
            'delivery_fee': delivery_fee,
            'has_preordered_edibles': has_preordered_edibles,
            'order_status': order_status,
            'hours_before_delivery': hours_before_delivery,
            'hours_since_order': hours_since_order,
            'is_preserved_flowers': is_preserved_flowers
        }
        
        result = FlowardPolicy.calculate_cancellation_refund(data)
        
        # Display result
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.markdown(f'<div class="result-amount">{format_currency(result["refund_amount"], currency)}</div>', unsafe_allow_html=True)
        st.markdown(f"<p style='text-align:center; font-size:1.2rem;'>Refund Type: {result['refund_type']}</p>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Explanation
        st.markdown('<div class="explanation-box">', unsafe_allow_html=True)
        st.markdown("### 📝 Explanation")
        for exp in result['explanation']:
            st.markdown(f"• {exp}")
        if result['bank_refund_permitted']:
            st.markdown("✅ **Bank refund can be permitted if customer refuses credit**")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Conversion option
        st.markdown("---")
        st.subheader("💱 Convert to Another Currency")
        convert_to = st.selectbox("Convert to:", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR', 'GBP'], index=6)
        if st.button("Convert", key="convert_cancel"):
            converted = convert_currency(result["refund_amount"], currency, convert_to)
            if converted:
                st.success(f"{format_currency(result['refund_amount'], currency)} ≈ **{format_currency(converted, convert_to)}**")
            else:
                st.error("Currency conversion failed. Please try again.")

# ==================== DELAY COMPENSATION ====================
elif scenario == "⏰ Delay Compensation":
    st.header("⏰ Delivery Delay Compensation Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Order Details")
        
        currency = st.selectbox("Currency", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR'], index=0)
        order_total = st.number_input("Total Order Amount", min_value=0.0, value=100.0, step=1.0)
        
        is_express = st.checkbox("Express Delivery")
        
        if is_express:
            delivery_charges_express = st.number_input("Express Delivery Charge", min_value=0.0, value=20.0, step=1.0)
            delivery_charges_normal = st.number_input("Normal Delivery Charge", min_value=0.0, value=10.0, step=1.0)
        else:
            delivery_charges_express = 0
            delivery_charges_normal = 0
    
    with col2:
        st.subheader("Delay Information")
        
        is_one_day_delay = st.checkbox("Delayed to Next Day")
        
        if not is_one_day_delay:
            delay_hours = st.number_input("Delay in Hours (from END of delivery slot)", min_value=0.0, value=1.0, step=0.5)
            
            if delay_hours < 2:
                st.info("🟡 Slight Delay (< 2 hours)")
            elif delay_hours < 4:
                st.warning("🟠 Minor Delay (2-4 hours)")
            else:
                st.error("🔴 Major Delay (4+ hours)")
        else:
            delay_hours = 24
            st.error("🔴 One Day Delay")
        
        customer_wants_order = st.radio("Does customer want to receive the order?", ["Yes", "No"]) == "Yes"
    
    if st.button("Calculate Compensation", key="calc_delay"):
        data = {
            'order_total': order_total,
            'delay_hours': delay_hours,
            'is_express': is_express,
            'is_one_day_delay': is_one_day_delay,
            'delivery_charges_normal': delivery_charges_normal,
            'delivery_charges_express': delivery_charges_express,
            'customer_wants_order': customer_wants_order
        }
        
        result = FlowardPolicy.calculate_delay_compensation(data)
        
        # Display result
        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        if isinstance(result["compensation_amount"], (int, float)):
            st.markdown(f'<div class="result-amount">{format_currency(result["compensation_amount"], currency)}</div>', unsafe_allow_html=True)
        st.markdown(f"<p style='text-align:center; font-size:1.2rem;'>Type: {result['compensation_type']}</p>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Explanation
        st.markdown('<div class="explanation-box">', unsafe_allow_html=True)
        st.markdown("### 📝 Explanation")
        for exp in result['explanation']:
            st.markdown(f"• {exp}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Conversion option
        if isinstance(result["compensation_amount"], (int, float)) and result["compensation_amount"] > 0:
            st.markdown("---")
            st.subheader("💱 Convert to Another Currency")
            convert_to = st.selectbox("Convert to:", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR', 'GBP'], index=6)
            if st.button("Convert", key="convert_delay"):
                converted = convert_currency(result["compensation_amount"], currency, convert_to)
                if converted:
                    st.success(f"{format_currency(result['compensation_amount'], currency)} ≈ **{format_currency(converted, convert_to)}**")
                else:
                    st.error("Currency conversion failed. Please try again.")

# ==================== PRODUCT ISSUE COMPENSATION ====================
elif scenario == "🎁 Product Issue Compensation":
    st.header("🎁 Product Issue Compensation Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Issue Details")
        
        currency = st.selectbox("Currency", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR'], index=0)
        
        issue_category = st.selectbox(
            "Issue Category",
            [
                "Flowers", "Vase", "Wrapping", "Card", 
                "Ribbon/Tag", "Balloon", "Stick",
                "Driver Behavior", "Edible Items", "Gift/Brand", 
                "Lilies", "Other"
            ]
        )
        
        # Issue type based on category
        issue_types = {
            "Flowers": [
                ("flowers_wrong_arrangement", "Wrong arrangement/completely wrong/different color"),
                ("flowers_noticeable_difference", "Noticeable difference in size/quantity/shape"),
                ("flowers_quality_issue", "Quality issue (ruptured petals/broken stems)"),
                ("flowers_completely_damaged", "Completely damaged flowers")
            ],
            "Vase": [
                ("vase_broken", "Broken vase"),
                ("vase_scratched", "Scratched vase"),
                ("vase_missing", "Arrangement without vase"),
                ("vase_no_water", "Vase without water"),
                ("vase_muddy_water", "Muddy or unclean water")
            ],
            "Wrapping": [
                ("wrapping_different", "Different wrapping (no disclaimer)"),
                ("wrapping_torn", "Torn wrapping paper")
            ],
            "Card": [
                ("card_minor_issue", "Missing QR/typo/formatting/torn card"),
                ("card_major_issue", "Wrong card (wrong name/message) or missing card")
            ],
            "Ribbon/Tag": [
                ("ribbon_missing", "Missing ribbon"),
                ("tag_missing", "Missing tag"),
                ("ribbon_torn", "Torn ribbon")
            ],
            "Balloon": [
                ("balloon_missing", "Missing balloon"),
                ("balloon_smoke_smell", "Balloon with smoke smell or dirt")
            ],
            "Stick": [
                ("ribbon_missing", "Missing stick (with SKU)"),
                ("ribbon_torn", "Broken/different stick")
            ],
            "Driver Behavior": [
                ("driver_minor", "Minor driver behavior issue"),
                ("driver_major", "Major driver behavior issue")
            ],
            "Edible Items": [
                ("edible_damaged", "Damaged/expired edible item"),
                ("edible_missing", "Missing edible item"),
                ("edible_different", "Different edible item")
            ],
            "Gift/Brand": [
                ("gift_missing", "Missing gift/perfume"),
                ("gift_damaged", "Damaged or expired gift"),
                ("gift_wrong", "Wrong gift delivered"),
                ("gift_low_quality", "Low quality gift")
            ],
            "Lilies": [
                ("lilies_unbloomed", "Unbloomed lilies")
            ],
            "Other": [
                ("product_unavailable", "Product not available"),
                ("duplicate_payment", "Duplicate payment issue"),
                ("wrong_city", "Wrong city delivery")
            ]
        }
        
        issue_options = issue_types.get(issue_category, [])
        if issue_options:
            issue_type_tuple = st.selectbox("Specific Issue", issue_options, format_func=lambda x: x[1])
            issue_type = issue_type_tuple[0]
        else:
            issue_type = "other"
    
    with col2:
        st.subheader("Amount Details")
        
        item_value = st.number_input("Item/Product Value", min_value=0.0, value=50.0, step=1.0)
        order_value = st.number_input("Total Order Value", min_value=0.0, value=100.0, step=1.0)
        
        # Additional options based on issue type
        severity = "minor"
        has_disclaimer = False
        
        if "quality" in issue_type or "gift_low_quality" in issue_type:
            severity = st.radio("Issue Severity", ["minor", "major"]).lower()
        
        if "lilies" in issue_type:
            has_disclaimer = st.checkbox("Order had disclaimer about lily stages")
            severity = st.radio("How many lilies unbloomed?", ["Minor (few)", "Major (most)"]).lower().split()[0]
    
    if st.button("Calculate Compensation", key="calc_product"):
        data = {
            'issue_type': issue_type,
            'item_value': item_value,
            'order_value': order_value,
            'currency': currency,
            'severity': severity,
            'has_disclaimer': has_disclaimer
        }
        
        result = FlowardPolicy.calculate_product_issue_compensation(data)
        
        # Display result
        if result["compensation_amount"] > 0:
            st.markdown('<div class="result-box">', unsafe_allow_html=True)
            st.markdown(f'<div class="result-amount">{format_currency(result["compensation_amount"], currency)}</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Options
        if result["options"]:
            st.markdown('<div class="options-box">', unsafe_allow_html=True)
            st.markdown("### 🎯 Resolution Options (in order)")
            for i, option in enumerate(result["options"], 1):
                st.markdown(f"**{i}.** {option}")
            st.markdown('</div>', unsafe_allow_html=True)
        
        # Explanation
        st.markdown('<div class="explanation-box">', unsafe_allow_html=True)
        st.markdown("### 📝 Policy Details")
        for exp in result['explanation']:
            st.markdown(f"• {exp}")
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Conversion option
        if result["compensation_amount"] > 0:
            st.markdown("---")
            st.subheader("💱 Convert to Another Currency")
            convert_to = st.selectbox("Convert to:", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR', 'GBP'], index=6)
            if st.button("Convert", key="convert_product"):
                converted = convert_currency(result["compensation_amount"], currency, convert_to)
                if converted:
                    st.success(f"{format_currency(result['compensation_amount'], currency)} ≈ **{format_currency(converted, convert_to)}**")
                else:
                    st.error("Currency conversion failed. Please try again.")

# ==================== CURRENCY CONVERTER ====================
elif scenario == "💱 Currency Converter":
    st.header("💱 Currency Converter")
    st.info("Using free ExchangeRate-API for real-time conversion")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        amount = st.number_input("Amount", min_value=0.0, value=100.0, step=1.0)
    
    with col2:
        from_currency = st.selectbox("From", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR', 'GBP'], index=0)
    
    with col3:
        to_currency = st.selectbox("To", ['SAR', 'AED', 'QAR', 'KWD', 'BHD', 'OMR', 'USD', 'EUR', 'GBP'], index=6)
    
    if st.button("Convert Currency", key="convert_standalone"):
        with st.spinner("Converting..."):
            converted = convert_currency(amount, from_currency, to_currency)
            if converted:
                st.markdown('<div class="result-box">', unsafe_allow_html=True)
                st.markdown(f'<div class="result-amount">{format_currency(amount, from_currency)} = {format_currency(converted, to_currency)}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Show rate
                rate = converted / amount if amount > 0 else 0
                st.info(f"📊 Exchange Rate: 1 {from_currency} = {rate:.4f} {to_currency}")
            else:
                st.error("❌ Currency conversion failed. Please check your internet connection and try again.")
    
    # Quick conversion table
    st.markdown("---")
    st.subheader("📊 Quick Conversion Reference")
    
    if st.checkbox("Show conversion table for common amounts"):
        amounts_to_show = [10, 50, 100, 500, 1000]
        
        st.markdown(f"| {from_currency} | {to_currency} |")
        st.markdown("|---------|---------|")
        
        for amt in amounts_to_show:
            converted = convert_currency(amt, from_currency, to_currency)
            if converted:
                st.markdown(f"| {format_currency(amt, from_currency)} | {format_currency(converted, to_currency)} |")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p><strong>🌸 Floward Refund & Compensation Calculator</strong></p>
    <p>Powered by free ExchangeRate-API | Built with Streamlit</p>
    <p><em>Always verify with Team Lead for complex cases</em></p>
</div>
""", unsafe_allow_html=True)

