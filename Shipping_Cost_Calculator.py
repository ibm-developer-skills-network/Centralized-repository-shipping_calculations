# Shipping Cost Calculator

print("Welcome to the Shipping Cost Calculator!")

# Customer information
name = input("Enter your name: ")

# Input package weight and shipping rate
weight = float(input("Enter package weight in kilograms: "))
rate = float(input("Enter shipping rate per kilogram: "))

if weight <= 0 or rate <= 0:
    print("Error: Weight and rate must be positive.")

else:
    # Calculate shipping cost
    shipping_cost = weight * rate

    # Shipping options
    print("\n1. Standard Shipping")
    print("2. Express Shipping")

    choice = input("Select shipping method: ")

    if choice == "1":
        method = "Standard"
        surcharge = 0
    elif choice == "2":
        method = "Express"
        surcharge = 15
    else:
        method = "Standard"
        surcharge = 0

    # Apply a 10% discount for packages of 20 kg or more
    if weight >= 20:
        discount = shipping_cost * 0.10
    else:
        discount = 0

    # Calculate final cost
    total = shipping_cost + surcharge - discount

    # Display shipping receipt
    print("\n===== SHIPPING RECEIPT =====")
    print(f"Customer: {name}")
    print(f"Package weight: {weight} kg")
    print(f"Shipping method: {method}")
    print(f"Base cost: ${shipping_cost:.2f}")
    print(f"Surcharge: ${surcharge:.2f}")
    print(f"Discount: ${discount:.2f}")
    print(f"Total cost: ${total:.2f} USD")
    print("============================")
    print("Thank you for choosing our service!")