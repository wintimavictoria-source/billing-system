import datetime

# Pre-defined product catalog: {item_id: (name, price)}
PRODUCT_CATALOG = {
    1: ("Laptop", 1200.00),
    2: ("Mouse", 25.00),
    3: ("Keyboard", 45.00),
    4: ("Monitor", 250.00)
}
TAX_RATE = 0.05  # 5% Tax

def run_billing_system():
    print("=== Welcome to the Retail Billing System ===")
    customer_name = input("Enter Customer Name: ").strip() or "Valued Customer"
    cart = []

    # Display Product Menu
    print("\nAvailable Products:")
    for pid, (name, price) in PRODUCT_CATALOG.items():
        print(f"[{pid}] {name} - ${price:.2f}")

    # Purchase Loop
    while True:
        try:
            choice = input("\nEnter Product ID to add (or press Enter to finish): ").strip()
            if choice == "":
                break
            
            product_id = int(choice)
            if product_id not in PRODUCT_CATALOG:
                print("Invalid Product ID. Please try again.")
                continue

            qty_input = input("Enter Quantity: ").strip()
            quantity = int(qty_input) if qty_input else 1
            if quantity <= 0:
                print("Quantity must be greater than 0.")
                continue

            # Add item to cart
            name, price = PRODUCT_CATALOG[product_id]
            cart.append({"name": name, "price": price, "qty": quantity})
            print(f"Added: {quantity}x {name}")

        except ValueError:
            print("Invalid input. Please enter numbers only.")

    # Generate Receipt if cart is not empty
    if cart:
        print_receipt(customer_name, cart)
    else:
        print("\nNo items selected. Order canceled.")

def print_receipt(customer, cart):
    print("\n" + "="*40)
    print(f"             INVOICE                    ")
    print("="*40)
    print(f"Customer: {customer}")
    print(f"Date:     {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("-"*40)
    print(f"{'Item':<18}{'Qty':<5}{'Price':<8}{'Total':<9}")
    print("-"*40)

    subtotal = 0.0
    for item in cart:
        item_total = item["price"] * item["qty"]
        subtotal += item_total
        print(f"{item['name']:<18}{item['qty']:<5}${item['price']:<7.2f}${item_total:<8.2f}")

    tax = subtotal * TAX_RATE
    grand_total = subtotal + tax

    print("-"*40)
    print(f"{'Subtotal:':<30}${subtotal:.2f}")
    print(f"{'Tax (5%):':<30}${tax:.2f}")
    print(f"{'Grand Total:':<30}${grand_total:.2f}")
    print("="*40)
    print("        Thank you for shopping!         ")
    print("="*40)

if __name__ == "__main__":
    run_billing_system()
