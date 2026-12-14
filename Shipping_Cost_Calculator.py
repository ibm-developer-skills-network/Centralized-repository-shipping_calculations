# Shipping Cost Calculator

## Input package weight and shipping rate
weight = float(input("Enter the package weight in kilograms: "))
rate = float(input("Enter the shipping rate per kilogram: "))


## Check that the inputs are valid
if weight <= 0 or rate <= 0:
    print("Weight and rate must both be greater than zero.")
else:
    ## Calculate shipping cost
    shipping_cost = weight * rate
 
    ## Display the result, rounded to 2 decimal places
    print(f"Shipping Cost: {shipping_cost:.2f} USD")

