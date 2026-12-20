# Name: Alisha
# Roll Number: 10142
# Unit: 2
# Question Number: 2.1 - helper module (billing_utils.py)

GST_RATE = 0.18


def tiered_discount_rate(subtotal):
    """Tiered discount: bigger bills get a bigger discount."""
    if subtotal >= 5000:
        return 0.10
    elif subtotal >= 2000:
        return 0.05
    elif subtotal >= 1000:
        return 0.02
    return 0.0


def gst_amount(amount, rate=GST_RATE):
    return amount * rate


def format_line(code, name, qty, price):
    return f"{code:<6}{name:<22}{qty:>5}{price:>10.2f}{qty * price:>12.2f}"
