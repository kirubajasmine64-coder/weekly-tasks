#  cart dictionary
cart = {}


# add items to cart
def add_item():
    item = input("Enter item name: ")
    price = float(input("Enter item price: "))
    cart[item] = price
    print("Item added to cart.")


#  remove items from cart
def remove_item():
    item = input("Enter item name to remove: ")
    
    if item in cart:
        del cart[item]
        print("Item removed from cart.")
    else:
        print("Item not found in cart.")


#  total bill
def calculate_total():
    total = sum(cart.values())
    return total


#  apply discount
def apply_discount(total):
    if total >= 500:
        discount = total * 0.10   # 10% discount
    else:
        discount = 0
    return total - discount, discount


# Function to display cart and bill
def display_bill():
    if not cart:
        print("Cart is empty.")
        return
    
    print("\n--- Cart Items ---")
    for item, price in cart.items():
        print(item, ":", price)
    
    total = calculate_total()
    final_amount, discount = apply_discount(total)
    
    print("Total Amount   :", total)
    print("Discount       :", discount)
    print("Final Amount   :", final_amount)


# Main menu function
def main():
    while True:
        print("\n--- Shopping Cart Menu ---")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. View Bill")
        print("4. Exit")
        
        choice = int(input("Enter your choice: "))
        
        if choice == 1:
            add_item()
        elif choice == 2:
            remove_item()
        elif choice == 3:
            display_bill()
        elif choice == 4:
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice.")


# Program execution starts here
main()
