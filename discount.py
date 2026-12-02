def apply_discount(price, discount):
    if isinstance(price, bool) or not isinstance(price, (int, float)):
        return 'The price should be a number.'
    if isinstance(discount, bool) or not isinstance(discount, (int, float)):
        return 'The discount should be a number.'

    if price <= 0:
        return 'The price should be greater than zero.'
    if discount < 0 or discount > 100:
        'The discount should be between 0 and 100.'
    final_price = price * (1 - discount / 100)
    return round(final_price, 10)