import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def exponentiation(a, b):
    return a ** b


def square_root(a, b=None):
    if a < 0:
        raise ValueError("Cannot find the square root of a negative number.")
    return math.sqrt(a)


def logarithm(a, b=None):
    if a <= 0:
        raise ValueError("Logarithm is only defined for positive numbers.")
    return math.log(a)


class Calculator:

    def __init__(self):
        self.operations = {}
        self.init()

    def init(self):
        self.operations["+"] = add
        self.operations["-"] = subtract
        self.operations["*"] = multiply
        self.operations["/"] = divide

    def add_operation(self, symbol, function):
        self.operations[symbol] = function

    def calculate(self, first_number, operation, second_number):

        if not isinstance(first_number, (int, float)):
            print("Error: The first value must be a number.")
            raise TypeError("First value must be a number.")

        if not isinstance(second_number, (int, float)):
            print("Error: The second value must be a number.")
            raise TypeError("Second value must be a number.")

        if operation not in self.operations:
            print("Error: Invalid operation.")
            raise ValueError("Invalid operation.")

        try:
            function = self.operations[operation]

            # Perform the calculation
            result = function(first_number, second_number)

            return result

        except Exception as error:
            print("Error:", error)
            raise


calculator = Calculator()

calculator.add_operation("**", exponentiation)
calculator.add_operation("sqrt", square_root)
calculator.add_operation("log", logarithm)


while True:

    print("\n===== CALCULATOR =====")
    print("Available operations:")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")
    print("** Exponentiation")
    print("sqrt Square root")
    print("log Logarithm")
    print("q  Quit")

    operation = input("\nEnter an operation: ")

    if operation.lower() == "q":
        print("Thank you for using the calculator!")
        break

    try:

        first_input = input("Enter the first number: ")

        first_number = float(first_input)

        if operation == "sqrt" or operation == "log":
            second_number = 0
        else:
            second_input = input("Enter the second number: ")
            second_number = float(second_input)

        result = calculator.calculate(
            first_number,
            operation,
            second_number
        )

        print("Result:", result)

    except ValueError:
        print("Error: Please enter valid numbers.")

    except Exception as error:
        print("Calculation failed:", error)