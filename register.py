#Create initial dictionary
student = {
    "name": "Alex",
    "age": 16,
    "grade": "B",
    "subjects": ["Math", "Science", "English"]
}
#Add a new key named 'club'
student["club"] = "Drame club"
#Update the grade
student["grade"] = "A"
#Remove the 'age' key from the dictionary
del student["age"]
#Print the second subject (index 1)
print("Second subject:", student["subjects"][1])
#Print the final dictionary
print("Final student dictionary:", student)