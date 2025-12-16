"""
Floward Refund and Compensation Policy Implementation
"""
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

class FlowardPolicy:
    """Implements Floward's refund and compensation policies"""
    
    # Currency codes and symbols
    CURRENCIES = {
        'SAR': {'symbol': 'SAR', 'name': 'Saudi Riyal'},
        'KWD': {'symbol': 'KWD', 'name': 'Kuwaiti Dinar'},
        'AED': {'symbol': 'AED', 'name': 'UAE Dirham'},
        'QAR': {'symbol': 'QAR', 'name': 'Qatari Riyal'},
        'BHD': {'symbol': 'BD', 'name': 'Bahraini Dinar'},
        'OMR': {'symbol': 'OMR', 'name': 'Omani Rial'},
        'USD': {'symbol': '$', 'name': 'US Dollar'},
        'EUR': {'symbol': '€', 'name': 'Euro'},
    }
    
    # Card compensation amounts by currency
    CARD_COMPENSATION = {
        'SAR': 40, 'AED': 40, 'QAR': 40,
        'KWD': 3, 'BHD': 3, 'OMR': 3,
        'USD': 10, 'EUR': 10
    }
    
    @staticmethod
    def calculate_cancellation_refund(data: Dict) -> Dict:
        """Calculate refund for order cancellation"""
        order_total = data['order_total']
        flowers_amount = data.get('flowers_amount', 0)
        brands_amount = data.get('brands_amount', 0)
        edible_amount = data.get('edible_amount', 0)
        delivery_fee = data.get('delivery_fee', 0)
        preordered_edibles = data.get('has_preordered_edibles', False)
        order_status = data['order_status']
        hours_before_delivery = data.get('hours_before_delivery', 0)
        hours_since_order = data.get('hours_since_order', 0)
        is_preserved_flowers = data.get('is_preserved_flowers', False)
        
        refund_amount = 0
        refund_type = "Credit"
        explanation = []
        
        # Preserved flowers - special handling
        if is_preserved_flowers:
            if order_status in ['Pending', 'Confirmed']:
                refund_amount = order_total
                explanation.append("Preserved flowers: Full refund including delivery (before dispatch)")
            elif order_status in ['Failed Delivery', 'Returned']:
                refund_amount = order_total - delivery_fee
                explanation.append("Preserved flowers: Full refund excluding delivery fees")
            return {
                'refund_amount': refund_amount,
                'refund_type': refund_type,
                'bank_refund_permitted': True,
                'explanation': explanation
            }
        
        # 24+ hours before delivery
        if hours_before_delivery >= 24:
            refund_amount = order_total
            explanation.append("Cancellation 24+ hours before delivery: Full refund as credit")
            refund_type = "Credit (Bank refund permitted if customer refuses)"
            
        # Within 24 hours of delivery
        elif hours_before_delivery > 0 and hours_before_delivery < 24:
            # Check if cancelled within first hour of order
            if hours_since_order <= 1:
                refund_amount = order_total
                explanation.append("Cancelled within first hour of order: Full refund")
            else:
                # Edible items handling
                edible_refund = edible_amount if not preordered_edibles else 0
                refund_amount = order_total - edible_amount + edible_refund
                explanation.append("Within 24 hours of delivery: Full refund to wallet")
                if not preordered_edibles and edible_amount > 0:
                    explanation.append(f"Edible items refunded: {edible_refund}")
                elif preordered_edibles:
                    explanation.append("Pre-ordered edibles (cakes/cupcakes) not refunded")
            refund_type = "Wallet"
            
        # Order status based refunds
        elif order_status in ['Preparing', 'Ready']:
            # Brands: 100% refund
            refund_amount = brands_amount
            explanation.append(f"Brands (100%): {brands_amount}")
            
            # Flowers: 50% refund
            flowers_refund = flowers_amount * 0.5
            refund_amount += flowers_refund
            explanation.append(f"Flowers (50%): {flowers_refund}")
            
            # Delivery fee refunded
            refund_amount += delivery_fee
            explanation.append(f"Delivery fee refunded: {delivery_fee}")
            
            # Edible items
            edible_refund = edible_amount if not preordered_edibles else 0
            refund_amount += edible_refund
            if edible_refund > 0:
                explanation.append(f"Edible items refunded: {edible_refund}")
            elif preordered_edibles:
                explanation.append("Pre-ordered edibles not refunded")
                
            refund_type = "Credit (Bank refund permitted if customer refuses)"
            
        elif order_status in ['Picked', 'Delivering', 'Failed Delivery', 'Returned']:
            # Brands: 100% refund
            refund_amount = brands_amount
            explanation.append(f"Brands (100%): {brands_amount}")
            
            # Flowers: 35% refund
            flowers_refund = flowers_amount * 0.35
            refund_amount += flowers_refund
            explanation.append(f"Flowers (35%): {flowers_refund}")
            
            # Delivery fee NOT refunded
            explanation.append("Delivery fee NOT refunded")
            
            # Edible items
            edible_refund = edible_amount if not preordered_edibles else 0
            refund_amount += edible_refund
            if edible_refund > 0:
                explanation.append(f"Edible items refunded: {edible_refund}")
            elif preordered_edibles:
                explanation.append("Pre-ordered edibles not refunded")
            
            # Special case: Failed/Returned with no contact after 24h
            if order_status in ['Failed Delivery', 'Returned']:
                explanation.append("Note: If no contact from collection team after 24h, full refund can be offered")
                
            refund_type = "Credit (Bank refund permitted if customer refuses)"
        
        return {
            'refund_amount': refund_amount,
            'refund_type': refund_type,
            'bank_refund_permitted': True,
            'explanation': explanation
        }
    
    @staticmethod
    def calculate_delay_compensation(data: Dict) -> Dict:
        """Calculate compensation for delivery delays"""
        order_total = data['order_total']
        delay_hours = data['delay_hours']
        is_express = data.get('is_express', False)
        is_one_day_delay = data.get('is_one_day_delay', False)
        delivery_charges_normal = data.get('delivery_charges_normal', 0)
        delivery_charges_express = data.get('delivery_charges_express', 0)
        customer_wants_order = data.get('customer_wants_order', True)
        
        compensation = 0
        compensation_type = "Credit"
        explanation = []
        
        # One day delay
        if is_one_day_delay:
            if customer_wants_order:
                compensation = order_total
                compensation_type = "Wallet Only"
                explanation.append("One day delay: Full refund as wallet credit after delivery")
            else:
                compensation = order_total
                compensation_type = "Credit (Bank permitted if refused)"
                explanation.append("One day delay (customer refuses order): Full refund")
            return {
                'compensation_amount': compensation,
                'compensation_type': compensation_type,
                'explanation': explanation
            }
        
        # Express delivery delays
        if is_express:
            if delay_hours < 2:
                compensation = order_total * 0.10
                delivery_diff = delivery_charges_express - delivery_charges_normal
                compensation += delivery_diff
                explanation.append(f"Express delivery <2hr delay: 10% ({order_total * 0.10:.2f})")
                explanation.append(f"Plus delivery charge difference: {delivery_diff:.2f}")
            else:
                explanation.append("Express >2hr delay: Customer experience team will contact")
                compensation_type = "To be determined by CX team"
        
        # Normal delivery delays
        else:
            if customer_wants_order:
                # After delivery compensation
                if delay_hours < 2:
                    compensation = order_total * 0.10
                    explanation.append(f"Slight delay (<2hrs): Up to 10% = {compensation:.2f}")
                elif delay_hours < 4:
                    compensation = order_total * 0.20
                    explanation.append(f"Minor delay (2-4hrs): Up to 20% = {compensation:.2f}")
                elif delay_hours >= 4:
                    compensation = order_total * 0.50
                    explanation.append(f"Major delay (4+hrs): Up to 50% = {compensation:.2f}")
                compensation_type = "Credit (after delivery)"
            else:
                # Customer doesn't want the order
                if delay_hours < 2:
                    compensation = order_total * 0.50
                    explanation.append(f"Slight delay (<2hrs), order refused: 50% = {compensation:.2f}")
                else:
                    compensation = order_total
                    explanation.append(f"Major delay (2+hrs), order refused: Full refund = {compensation:.2f}")
                compensation_type = "Credit (Bank permitted if refused)"
        
        return {
            'compensation_amount': compensation,
            'compensation_type': compensation_type,
            'explanation': explanation
        }
    
    @staticmethod
    def calculate_product_issue_compensation(data: Dict) -> Dict:
        """Calculate compensation for product quality issues"""
        issue_type = data['issue_type']
        item_value = data['item_value']
        order_value = data['order_value']
        currency = data.get('currency', 'SAR')
        severity = data.get('severity', 'minor')
        
        compensation = 0
        options = []
        explanation = []
        
        # Flowers Issues
        if issue_type == 'flowers_wrong_arrangement':
            options = ["Replacement (Primary)", "Full refund of item (if replacement refused)"]
            compensation = item_value
            explanation.append("Wrong arrangement: Offer replacement first, then full refund if refused")
            
        elif issue_type == 'flowers_noticeable_difference':
            compensation = item_value * 0.20
            options = ["20% credit compensation", "Replacement (if refused)"]
            explanation.append(f"Noticeable difference in size/quantity/color: 20% = {compensation:.2f}")
            
        elif issue_type == 'flowers_quality_issue':
            if severity == 'minor':
                compensation = item_value * 0.20
                options = ["20% credit compensation", "Replacement (if unsatisfied)"]
                explanation.append(f"Minor quality issue: 20% = {compensation:.2f}")
            else:  # major
                compensation = item_value * 0.50
                options = ["50% credit compensation", "Replacement (if unsatisfied)"]
                explanation.append(f"Major quality issue: 50% = {compensation:.2f}")
                
        elif issue_type == 'flowers_completely_damaged':
            options = ["Replacement (Primary)", "Full refund (if replacement refused)"]
            compensation = item_value
            explanation.append("Completely damaged: Offer replacement first, full refund if refused")
            
        # Vase Issues
        elif issue_type == 'vase_broken':
            options = ["Replacement (Primary)", "Full refund of item (if refused)"]
            compensation = item_value
            explanation.append("Broken vase: Offer replacement first, full refund if refused")
            
        elif issue_type == 'vase_scratched':
            compensation = item_value * 0.20
            options = ["20% credit", "Replacement (if unsatisfied)"]
            explanation.append(f"Scratched vase: 20% = {compensation:.2f}")
            
        elif issue_type == 'vase_missing':
            options = ["Replacement after OPs check", "20% credit if still unsatisfied", "Full refund if replacement refused"]
            compensation = item_value * 0.20
            explanation.append("Missing vase: Replacement → 20% bad experience → Full refund")
            
        elif issue_type == 'vase_no_water':
            compensation = item_value * 0.10
            options = ["10% wallet credit only"]
            explanation.append(f"Vase without water: 10% = {compensation:.2f}")
            
        elif issue_type == 'vase_muddy_water':
            compensation = item_value * 0.10
            options = ["Up to 10% credit"]
            explanation.append(f"Muddy/unclean water: Up to 10% = {compensation:.2f}")
            
        # Wrapping Issues
        elif issue_type == 'wrapping_different':
            compensation = item_value * 0.20
            options = ["20% wallet credit only"]
            explanation.append(f"Different wrapping (no disclaimer): 20% = {compensation:.2f}")
            
        elif issue_type == 'wrapping_torn':
            compensation = item_value * 0.10
            options = ["Up to 10% credit"]
            explanation.append(f"Torn wrapping: Up to 10% = {compensation:.2f}")
            
        # Card Issues
        elif issue_type == 'card_minor_issue':
            compensation = FlowardPolicy.CARD_COMPENSATION.get(currency, 10)
            options = [f"{compensation} {currency} credit"]
            explanation.append(f"Card issue (QR/typo/formatting/torn): {compensation} {currency}")
            
        elif issue_type == 'card_major_issue':
            options = ["Apology bouquet with correct card (Primary)", "Full refund of order (if bouquet refused)"]
            compensation = order_value
            explanation.append("Wrong/missing card: Apology bouquet → Full refund if refused")
            
        # Ribbon/Tag Issues
        elif issue_type in ['ribbon_missing', 'tag_missing']:
            options = ["Refund item amount", "Up to 10% if amount refused"]
            compensation = item_value * 0.10
            explanation.append(f"Missing ribbon/tag: Item amount or up to 10% = {compensation:.2f}")
            
        elif issue_type == 'ribbon_torn':
            compensation = item_value * 0.10
            options = ["Up to 10% credit"]
            explanation.append(f"Torn ribbon: Up to 10% = {compensation:.2f}")
            
        # Balloon Issues
        elif issue_type == 'balloon_missing':
            options = ["Refund balloon amount", "Up to 10% if amount refused"]
            compensation = item_value * 0.10
            explanation.append(f"Missing balloon: Balloon amount or up to 10% = {compensation:.2f}")
            
        elif issue_type == 'balloon_smoke_smell':
            compensation = item_value * 0.10
            options = ["Up to 10% credit"]
            explanation.append(f"Balloon smell/dirt: Up to 10% = {compensation:.2f}")
            
        # Driver Behavior
        elif issue_type == 'driver_minor':
            compensation = order_value * 0.10
            options = ["Up to 10% credit"]
            explanation.append(f"Minor driver issue: Up to 10% = {compensation:.2f}")
            explanation.append("Issue must be raised to OPs team")
            
        elif issue_type == 'driver_major':
            compensation = order_value * 0.50
            options = ["Up to 50% credit"]
            explanation.append(f"Major driver issue: Up to 50% = {compensation:.2f}")
            explanation.append("Issue must be raised to OPs team")
            
        # Edible Items
        elif issue_type == 'edible_damaged':
            options = ["Replacement (check with OPs)", "20% + replacement if unsatisfied", "Full refund if refused"]
            compensation = item_value
            explanation.append("Damaged/expired edible: Replacement → Full refund")
            
        elif issue_type == 'edible_missing':
            options = ["Replacement (check with OPs)", "20% + replacement if unsatisfied", "Full refund if refused"]
            compensation = item_value
            explanation.append("Missing edible: Replacement → Full refund")
            
        elif issue_type == 'edible_different':
            options = ["Replacement (check with OPs)", "20% + replacement if unsatisfied", "Full wallet refund if refused"]
            compensation = item_value
            explanation.append("Different edible: Replacement → Wallet refund only")
            
        # Gift/Brand Issues
        elif issue_type == 'gift_missing':
            options = ["Replacement (check with OPs)", "20% + replacement if unsatisfied", "Full refund if refused"]
            compensation = item_value
            explanation.append("Missing gift: Replacement → Full refund")
            
        elif issue_type == 'gift_damaged':
            options = ["Replacement", "20% + replacement if unsatisfied", "Full refund if refused"]
            compensation = item_value
            explanation.append("Damaged/expired gift: Replacement → Full refund")
            
        elif issue_type == 'gift_wrong':
            options = ["Exchange", "20% + exchange if unsatisfied", "Full refund after return & verification"]
            compensation = item_value
            explanation.append("Wrong gift: Exchange → Return item → Full refund")
            
        elif issue_type == 'gift_low_quality':
            if severity == 'minor':
                compensation = item_value * 0.20
                options = ["Exchange (check with OPs)", "20% wallet credit if refused"]
                explanation.append(f"Low quality gift (minor): Exchange or 20% = {compensation:.2f}")
            else:
                options = ["Exchange (check with OPs)", "Full resolution"]
                explanation.append("Low quality gift: Exchange offered")
                
        # Lilies Issues
        elif issue_type == 'lilies_unbloomed':
            has_disclaimer = data.get('has_disclaimer', False)
            if has_disclaimer:
                compensation = item_value * 0.20
                options = ["Up to 20% bad experience"]
                explanation.append(f"Unbloomed lilies (with disclaimer): 20% = {compensation:.2f}")
            else:
                if severity == 'minor':
                    compensation = item_value * 0.20
                    options = ["20% compensation", "Replacement if unsatisfied", "Alternative", "Full credit if no alternative"]
                    explanation.append(f"Minor unbloomed (no disclaimer): 20% → Replacement → Alternative → Full refund")
                else:
                    compensation = item_value * 0.50
                    options = ["50% compensation", "Replacement if unsatisfied", "Alternative", "Full credit if no alternative"]
                    explanation.append(f"Major unbloomed (no disclaimer): 50% → Replacement → Alternative → Full refund")
                    
        # Product Not Available
        elif issue_type == 'product_unavailable':
            options = ["Replacement", "20% + replacement if unsatisfied", "Full refund if refused"]
            compensation = order_value
            explanation.append("Product unavailable: Replacement → 20% bad experience → Full refund")
            
        # Duplicate Payment
        elif issue_type == 'duplicate_payment':
            options = ["Wallet credit (Primary)", "Bank refund"]
            compensation = order_value
            explanation.append("Duplicate payment: Full refund to wallet or bank")
            
        # Wrong City
        elif issue_type == 'wrong_city':
            options = ["Full credit refund (unless sender added wrong location)"]
            compensation = order_value
            explanation.append("Wrong city: Full refund as credit")
            
        return {
            'compensation_amount': compensation,
            'options': options,
            'explanation': explanation
        }

