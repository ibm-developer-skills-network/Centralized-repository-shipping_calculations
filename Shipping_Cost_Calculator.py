# Shipping Cost Calculator

## Input package weight and shipping rate
weight = float(input("Enter the package weight in kilograms: "))
rate = float(input("Enter the shipping rate per kilogram: "))

## Calculate shipping cost
shipping_cost = weight * rate

## Display the result
print(f"For a package weighing {weight} kg, the shipping cost at a rate of {rate} per kg is: {shipping_cost:.2f}")

