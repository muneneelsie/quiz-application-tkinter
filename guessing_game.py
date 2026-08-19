import random
#Import the 'random' module
#Generate a random integer between 1 and 100
random_number = random.randint(1, 100)
print ("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
guessed_correctly = False
while not guessed_correctly:
    user_input = input("Please enter your guess: ")
    guess = int(user_input)
    if guess < random_number:
        print("Too low! Try again.")
    elif guess > random_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number!")
        guessed_correctly = True
    