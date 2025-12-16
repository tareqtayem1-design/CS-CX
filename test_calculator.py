"""
Test script for Floward Policy Calculator
Run this to verify everything works correctly
"""
from floward_policy import FlowardPolicy
from datetime import datetime

def test_cancellation_refund():
    """Test cancellation refund calculation"""
    print("=" * 60)
    print("TEST 1: Cancellation Refund (24+ hours before delivery)")
    print("=" * 60)
    
    data = {
        'order_total': 150.0,
        'flowers_amount': 80.0,
        'brands_amount': 50.0,
        'edible_amount': 20.0,
        'delivery_fee': 10.0,
        'has_preordered_edibles': False,
        'order_status': 'Confirmed',
        'hours_before_delivery': 48,  # 2 days before
        'hours_since_order': 1,
        'is_preserved_flowers': False
    }
    
    result = FlowardPolicy.calculate_cancellation_refund(data)
    
    print(f"Order Total: {data['order_total']} SAR")
    print(f"Hours before delivery: {data['hours_before_delivery']}")
    print(f"Order Status: {data['order_status']}")
    print(f"\n✅ REFUND AMOUNT: {result['refund_amount']} SAR")
    print(f"Refund Type: {result['refund_type']}")
    print("\nExplanation:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

def test_delay_compensation():
    """Test delay compensation calculation"""
    print("=" * 60)
    print("TEST 2: Delay Compensation (3 hour delay)")
    print("=" * 60)
    
    data = {
        'order_total': 200.0,
        'delay_hours': 3,
        'is_express': False,
        'is_one_day_delay': False,
        'delivery_charges_normal': 10.0,
        'delivery_charges_express': 20.0,
        'customer_wants_order': True
    }
    
    result = FlowardPolicy.calculate_delay_compensation(data)
    
    print(f"Order Total: {data['order_total']} AED")
    print(f"Delay: {data['delay_hours']} hours")
    print(f"Customer wants order: {data['customer_wants_order']}")
    print(f"\n✅ COMPENSATION: {result['compensation_amount']} AED")
    print(f"Type: {result['compensation_type']}")
    print("\nExplanation:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

def test_product_issue():
    """Test product issue compensation"""
    print("=" * 60)
    print("TEST 3: Product Issue (Broken Vase)")
    print("=" * 60)
    
    data = {
        'issue_type': 'vase_broken',
        'item_value': 80.0,
        'order_value': 150.0,
        'currency': 'QAR',
        'severity': 'minor',
        'has_disclaimer': False
    }
    
    result = FlowardPolicy.calculate_product_issue_compensation(data)
    
    print(f"Issue: Broken Vase")
    print(f"Item Value: {data['item_value']} QAR")
    print(f"\n✅ COMPENSATION: {result['compensation_amount']} QAR")
    print("\nResolution Options:")
    for i, option in enumerate(result['options'], 1):
        print(f"  {i}. {option}")
    print("\nExplanation:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

def test_flowers_quality():
    """Test flowers quality issue"""
    print("=" * 60)
    print("TEST 4: Flowers Quality Issue (Major)")
    print("=" * 60)
    
    data = {
        'issue_type': 'flowers_quality_issue',
        'item_value': 120.0,
        'order_value': 180.0,
        'currency': 'SAR',
        'severity': 'major',
        'has_disclaimer': False
    }
    
    result = FlowardPolicy.calculate_product_issue_compensation(data)
    
    print(f"Issue: Major quality issue with flowers")
    print(f"Item Value: {data['item_value']} SAR")
    print(f"\n✅ COMPENSATION: {result['compensation_amount']} SAR")
    print("\nResolution Options:")
    for i, option in enumerate(result['options'], 1):
        print(f"  {i}. {option}")
    print("\nExplanation:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

def test_order_status_cancellation():
    """Test cancellation with order status 'Picked'"""
    print("=" * 60)
    print("TEST 5: Cancellation (Order Status: Picked)")
    print("=" * 60)
    
    data = {
        'order_total': 200.0,
        'flowers_amount': 100.0,
        'brands_amount': 80.0,
        'edible_amount': 20.0,
        'delivery_fee': 15.0,
        'has_preordered_edibles': True,
        'order_status': 'Picked',
        'hours_before_delivery': -2,  # Already past delivery time
        'hours_since_order': 5,
        'is_preserved_flowers': False
    }
    
    result = FlowardPolicy.calculate_cancellation_refund(data)
    
    print(f"Order Total: {data['order_total']} SAR")
    print(f"Flowers: {data['flowers_amount']} | Brands: {data['brands_amount']} | Edibles: {data['edible_amount']}")
    print(f"Order Status: {data['order_status']}")
    print(f"Has pre-ordered edibles: {data['has_preordered_edibles']}")
    print(f"\n✅ REFUND AMOUNT: {result['refund_amount']} SAR")
    print(f"Refund Type: {result['refund_type']}")
    print("\nBreakdown:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

def test_card_issue():
    """Test card issue compensation"""
    print("=" * 60)
    print("TEST 6: Card Issue (Wrong message)")
    print("=" * 60)
    
    data = {
        'issue_type': 'card_major_issue',
        'item_value': 50.0,
        'order_value': 180.0,
        'currency': 'AED',
        'severity': 'minor',
        'has_disclaimer': False
    }
    
    result = FlowardPolicy.calculate_product_issue_compensation(data)
    
    print(f"Issue: Wrong card (offensive message)")
    print(f"Order Value: {data['order_value']} AED")
    print(f"\n✅ COMPENSATION: {result['compensation_amount']} AED")
    print("\nResolution Options:")
    for i, option in enumerate(result['options'], 1):
        print(f"  {i}. {option}")
    print("\nExplanation:")
    for exp in result['explanation']:
        print(f"  • {exp}")
    print()

if __name__ == "__main__":
    print("\n🌸 FLOWARD POLICY CALCULATOR - TEST SUITE 🌸\n")
    
    try:
        test_cancellation_refund()
        test_delay_compensation()
        test_product_issue()
        test_flowers_quality()
        test_order_status_cancellation()
        test_card_issue()
        
        print("=" * 60)
        print("✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print("\n💡 TIP: Run the Streamlit app with:")
        print("   streamlit run app_streamlit.py")
        print()
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        print("\nPlease check the code and try again.")

