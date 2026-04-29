from decimal import Decimal
import re

def parse_price(price_str):
    if not price_str:
        return Decimal('0')
    
    s = str(price_str).strip().lower().replace(',', '').replace(' ', '')
    # Skip leading non-digits (e.g., "Rs. ", "₹")
    first_digit = re.search(r'\d', s)
    if not first_digit:
        return Decimal('0')
    s = s[first_digit.start():]

    match = re.match(r'^([\d.]+)([a-z]*).*$', s)
    if not match:
        return Decimal('0')

    try:
        amount = Decimal(match.group(1))
    except:
        return Decimal('0')
    unit = match.group(2)

    if unit in ['k', 'k.']:        # Thousands
        return amount * Decimal('1000')
    elif unit in ['l', 'lac', 'lakh', 'lacs', 'lakhs']:
        return amount * Decimal('100000')
    elif unit in ['cr', 'crore', 'crores']:
        return amount * Decimal('10000000')
    else:
        return amount

tests = ["80L", "1.5Cr", "50,000", "80 L", "30 Lakhs", "25000", "80L/-", "Rs. 80L", "25,00,000"]
for t in tests:
    print(f"'{t}' -> {parse_price(t)}")
