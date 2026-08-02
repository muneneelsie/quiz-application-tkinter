#Create the initial grocery list of items
grocery_list = ["Tomatoes", "Onions", "Spinach", "Bananas", "Milk"]
#Print the first item in the grocery list
print("The first item is:", grocery_list[0])
#Print the last three items using slicing
print("The last three items are:", grocery_list[-3:])
#Append "Garlic" to the grocery list
grocery_list.append("Garlic")
#Insert "bread" at inedex 1
grocery_list.insert(1, "Bread")
#Remove "Spinach" from the grocery list
grocery_list.remove("Spinach")
#Pop the item at index 2 into purchased_item
purchased_item = grocery_list.pop(2)
#Delete the item at index 0
del grocery_list[0]
#Print purchased_item before clearing the grocery list
print("Purchased item:", purchased_item)
#Clear the list and print the final list
grocery_list.clear()
print("Final grocery list:", grocery_list)