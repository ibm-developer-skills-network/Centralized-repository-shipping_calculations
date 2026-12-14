# Delivery Time Estimator
import math
 
## Input the delivery distance and how far a truck travels per day
distance = float(input("Enter the delivery distance in kilometers: "))
km_per_day = float(input("Enter the distance covered per day in kilometers: "))
 
## Check that the inputs are valid
if distance <= 0 or km_per_day <= 0:
    print("Distance and daily distance must both be greater than zero.")
else:
    ## Estimate delivery time, rounded up to whole days
    days = math.ceil(distance / km_per_day)
    print(f"Estimated delivery time: {days} day(s)")
