
# Name: Bhaskar Ranjan
# Roll Number: YOUR_ROLL_NUMBER
# Unit: 2
# Question Number: Q2.1

from datetime import datetime
import math
import billing_utils

# Product inventory using a nested dictionary
inventory = {
    "P101": {"name": "Notebook", "price": 60, "stock": 30},
    "P102": {"name": "Pen Pack", "price": 40, "stock": 40},
    "P103": {"name": "USB Drive", "price": 450, "stock": 15},
    "P104": {"name": "Headphones", "price": 1200, "stock": 10},
    "P105": {"name": "Water Bottle", "price": 250, "stock": 20}
}


def display_products():
    print("\n========== AVAILABLE PRODUCTS ==========")
    print(f"{'Product ID':<12}{'Product Name':<18}{'Price':<12}{'Stock'}")
    print("-" * 55)

    for product_id, details in inventory.items():
        print(
            f"{product_id:<12}"
            f"{details['name']:<18}"
            f"Rs.{details['price']:<9}"
            f"{details['stock']}"
        )

    print("=" * 55)


def calculate_discount(subtotal):
    if subtotal >= 1000:
        return subtotal * 0.05
    elif subtotal >= 500:
        return subtotal * 0.02
    return 0


def generate_invoice(cart):
    subtotal = 0

    print("\n========== CUSTOMER INVOICE ==========")
    print("Date:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("-" * 55)
    print(f"{'Product':<18}{'Qty':<8}{'Price':<12}{'Total'}")
    print("-" * 55)

    for item in cart:
        product_id, quantity = item
        product = inventory[product_id]

        total = product["price"] * quantity
        subtotal += total

        print(
            f"{product['name']:<18}"
            f"{quantity:<8}"
            f"Rs.{product['price']:<9}"
            f"Rs.{total}"
        )

    discount = calculate_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = taxable_amount * 0.05
    grand_total = taxable_amount + gst

    print("-" * 55)
    print(f"Subtotal:       Rs.{subtotal:.2f}")
    print(f"Discount:       Rs.{discount:.2f}")
    print(f"GST (5%):       Rs.{gst:.2f}")
    print(f"Grand Total:    Rs.{grand_total:.2f}")
    print(f"Amount Payable: Rs.{math.ceil(grand_total)}")
    print("=" * 55)


def main():
    cart = []

    print("WELCOME TO RETAIL BILLING SYSTEM")

    # Display products before taking customer input
    display_products()

    while True:
        product_id = input(
            "\nEnter Product ID (or DONE to finish): "
        ).upper().strip()

        if product_id == "DONE":
            break

        if product_id not in inventory:
            print("Invalid Product ID! Please check the product list.")
            continue

        if inventory[product_id]["stock"] == 0:
            print("Sorry, this product is out of stock.")
            continue

        try:
            quantity = int(input("Enter Quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            if quantity > inventory[product_id]["stock"]:
                print("Not enough stock available!")
                continue

            cart.append((product_id, quantity))

            # Reduce available stock
            inventory[product_id]["stock"] -= quantity

            print("Product added to cart successfully!")

        except ValueError:
            print("Please enter a valid number for quantity.")

    if cart:
        generate_invoice(cart)
    else:
        print("\nYour cart is empty. No invoice generated.")


if __name__ == "__main__":
    main()
