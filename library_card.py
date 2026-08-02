card_number = "LIB2026KENYA"
#Slicing breakdown of the card number
#L I B 2 0 2 6 K E N Y A
#0 1 2 3 4 5 6 7 8 9 10 11
#First three characters (Indices 0, 1, 2)
prefix = card_number[0:3]
#Last five characters (Using negative indices starting from -5)
suffix = card_number[-5:]
#Middle section (Indices 3, 4, 5, 6 for '2026')
year = card_number[3:7]
#Print the results
print(f"Card Number: {card_number}")
print(f"Prefix (First three characters): {prefix}")
print(f"Suffix (Last five characters): {suffix}")
print(f"Year (Middle section): {year}")