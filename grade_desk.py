score = 85
#Check for invalid scores first, then assign grade
if score < 0 or score > 100:
    print("Invalid score.")
elif score >= 80:
    print("Grade: A")
elif score >= 60:
    print("Grade: B")
elif score >= 40:
    print("Grade: C")
else:
    print("Grade: D")