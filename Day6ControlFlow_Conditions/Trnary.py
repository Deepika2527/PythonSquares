'''variable = value_if_true if condition else value_if_false'''

age = 20
status = "Adult" if age >= 18 else "Minor"
print(status)    # Adult

cart = []

message = "Add more items the cart is empty" if not cart else "items are ther in cart"
print(message)
'''netsed- variable = value1 if condition1 else value2 if condition2 else value3'''

'''Store speed = 80. Using a nested ternary, set status to "Too fast" if speed > 100, "Normal" if speed > 60, else "Slow".'''


speed = 80
print( "TooFast..."  if speed>100 else "Normal" if speed>60  else "slow")

'''variable = value1 if condition1 else value2 if condition2 else value3 if condition3 else value4'''