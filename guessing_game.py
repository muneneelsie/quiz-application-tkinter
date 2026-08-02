import random
#Import the 'random' module
#Generate a random integer between 1 and 100
random_number = random.randint(1, 100)
print ("Welcome to the Number Guessing Game!")
print("I am thinking of a number between 1 and 100.")
#Use 'while' loop to allow the user to guess multiple times
guessed_correctly = False
while not guessed_correctly:
    #Prompt player to enter guess as a string
    user_input = input("Please enter your guess: ")
    #Convert the input string to an integer
    guess = int(user_input)
    #Check if the guess is correct, too high, or too low
    if guess < random_number:
        print("Too low! Try again.")
    elif guess > random_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed the correct number!")
        guessed_correctly = True
    