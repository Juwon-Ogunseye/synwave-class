# calculator.py
# A simple calculator program for beginners.
# It can add, subtract, multiply and divide two numbers.


# ---------- SECTION 1: Getting a valid number from the user ----------
def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        text = input(prompt)          # Get what the user typed (as text)
        try:
            return float(text)        # Try to turn the text into a number
        except ValueError:
            # This runs if the text is not a number (like "abc")
            print("Invalid input. Please enter a number, like 5 or 3.14.")


# ---------- SECTION 2: The math functions ----------
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # Dividing by zero is not possible, so we check first
    if b == 0:
        return None                   # None means "no result"
    return a / b


# ---------- SECTION 3: Showing the menu ----------
def show_menu():
    print("\n===== SIMPLE CALCULATOR =====")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")


# ---------- SECTION 4: The main program ----------
def main():
    print("Welcome to the Simple Calculator!")

    # This loop lets the user do many calculations
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        # Option 5: leave the program
        if choice == "5":
            print("Thank you for using the calculator. Goodbye!")
            break                     # Stops the loop and ends the program

        # Check that the choice is one of the valid operations
        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please enter a number from 1 to 5.")
            continue                  # Go back to the start of the loop

        # Ask the user for two numbers
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")

        # Do the calculation based on the user's choice
        if choice == "1":
            result = add(num1, num2)
            print(f"Result: {num1} + {num2} = {result}")

        elif choice == "2":
            result = subtract(num1, num2)
            print(f"Result: {num1} - {num2} = {result}")

        elif choice == "3":
            result = multiply(num1, num2)
            print(f"Result: {num1} * {num2} = {result}")

        elif choice == "4":
            result = divide(num1, num2)
            if result is None:
                # divide() gave us None, so the second number was 0
                print("Error: You cannot divide by zero.")
            else:
                print(f"Result: {num1} / {num2} = {result}")


# ---------- SECTION 5: Start the program ----------
main()