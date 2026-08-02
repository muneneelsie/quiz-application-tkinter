#Calculate the total bill with discount and print it
mandazi_count = 3
mandazi_price = 20
juice_count = 2
juice_price = 50
discount = 10
#Calculate the subtotal and final cost after applying the discount
subtotal = (mandazi_count * mandazi_price) + (juice_count * juice_price)
final_cost = subtotal - discount
print(f"The total bill is: Ksh {final_cost}")