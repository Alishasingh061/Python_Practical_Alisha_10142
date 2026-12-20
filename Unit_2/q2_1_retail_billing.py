# Name: Alisha
# Roll Number: 10142
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import math
import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Basmati Rice 5kg", "price": 520.0, "stock": 20, "category": "Grocery"},
    "P102": {"name": "Notebook (200pg)", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P103": {"name": "Ball Pen Pack", "price": 85.0, "stock": 60, "category": "Stationery"},
    "P104": {"name": "Bluetooth Speaker", "price": 1499.0, "stock": 8, "category": "Electronics"},
    "P105": {"name": "Olive Oil 1L", "price": 640.0, "stock": 15, "category": "Grocery"},
    "P106": {"name": "USB Cable", "price": 199.0, "stock": 40, "category": "Electronics"},
}
promo_categories = {"Grocery", "Stationery"}  # promotional set
PROMO_EXTRA = 0.05

cart = []  # list of (code, qty)

print("=== STORE INVENTORY ===")
print(f"{'Code':<6}{'Item':<22}{'Price':>10}{'Stock':>8}  Category")
for code, item in inventory.items():
    print(f"{code:<6}{item['name']:<22}{item['price']:>10.2f}{item['stock']:>8}  {item['category']}")

print("\nAdd items to cart. Type 'done' when finished.")
while True:
    code = input("Product code: ").strip().upper()
    if code == "DONE":
        break
    if code not in inventory:
        print("  Invalid code, try again.")
        continue
    try:
        qty = int(input("  Quantity: "))
    except ValueError:
        print("  Quantity must be a whole number.")
        continue
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
        continue
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}")

if not cart:
    print("Cart is empty. Exiting.")
    raise SystemExit

# Set operations
purchased_categories = {inventory[c]["category"] for c, _ in cart}
promo_hit = purchased_categories & promo_categories
non_promo = purchased_categories - promo_categories
not_bought_promos = promo_categories - purchased_categories

subtotal = sum(inventory[c]["price"] * q for c, q in cart)
promo_total = sum(inventory[c]["price"] * q for c, q in cart if inventory[c]["category"] in promo_categories)
promo_discount = promo_total * PROMO_EXTRA
rate = bu.tiered_discount_rate(subtotal)
tier_discount = subtotal * rate
taxable = subtotal - tier_discount - promo_discount
gst = bu.gst_amount(taxable)
grand_total = math.ceil(taxable + gst)

now = datetime.datetime.now()
print("\n" + "=" * 60)
print("                     TAX INVOICE")
print(f"       Date/Time: {now.strftime('%d-%m-%Y %H:%M:%S')}")
print("=" * 60)
print(f"{'Code':<6}{'Item':<22}{'Qty':>5}{'Price':>10}{'Amount':>12}")
print("-" * 60)
for c, q in cart:
    print(bu.format_line(c, inventory[c]["name"], q, inventory[c]["price"]))
print("-" * 60)
print(f"{'Subtotal':<48}{subtotal:>12.2f}")
print(f"{f'Tier discount ({rate * 100:.0f}%)':<48}{-tier_discount:>12.2f}")
print(f"{f'Promo discount ({PROMO_EXTRA * 100:.0f}% on promo categories)':<48}{-promo_discount:>12.2f}")
print(f"{'GST (18%)':<48}{gst:>12.2f}")
print(f"{'GRAND TOTAL (rounded up)':<48}{grand_total:>12.2f}")
print("=" * 60)
print("Categories purchased     :", sorted(purchased_categories))
print("Promotional categories hit:", sorted(promo_hit))
print("Non-promotional purchased :", sorted(non_promo))
print("Promos not yet used       :", sorted(not_bought_promos))
