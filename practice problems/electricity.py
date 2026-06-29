# problem statement:
# calculate the electricity bill using the conditions :
# 1.First 100 units  --> 5/unit
# 2.next 100 units  --> 7/unit
# 3.Above 200 units --> 10/

# take te inputs as units


units = int(input(" Enter the unit"))
if units <= 100:
    # bill for the first 100 units

    bill = units *5
if units <= 200:

# first 100 units will be 5/unit
# next 100 units will be 7/unit
    bill = (100*5) +((units - 100) * 7)
else:


# first 100  -- 5
# next 100 units --7
# above 200 units --10
    bill = (100*5) + (100*7) + ((units - 200)*10)
    print("Final bill:", bill)