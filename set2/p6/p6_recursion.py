# Date: November 30, 2026
# P6 - RECURSION TOOLKIT
# Name: EGIE BOY P. DELA CRUZ
# Section: IV-BSIT A

# This program demonstrates recursion through factorial,
# Fibonacci, summation, and recursive searching.


# Function 1: Factorial
# Base case: n is 0 or 1, return 1.
# Recursive call: factorial(n - 1).

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Function 2: Fibonacci
# Base case: n is 0 or 1, return n.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).

def fibonacci(n):
    if n == 0 or n == 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Function 3: Summation
# Base case: n is 0, return 0.
# Recursive call: n + sum_numbers(n - 1).

def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Function 4: Recursive Search
# Base case: if the list is empty, return False.
# Base case: if the first item matches the target, return True.
# Recursive call: search the remaining list.

def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Main program menu

def main():
    while True:
        print("\n========================================")
        print("          RECURSION TOOLKIT")
        print("   Name: EGIE BOY P. DELA CRUZ")
        print("   Section: IV-BSIT A")
        print("========================================")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Summation")
        print("[4] Recursive Search")
        print("[5] Exit")

        choice = input("Enter your choice (1-5): ")

        # Factorial
        if choice == "1":
            try:
                n = int(input("Enter a non-negative integer: "))

                if n < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Factorial of {n} is {factorial(n)}")

            except ValueError:
                print("Invalid input. Please enter an integer.")

        # Fibonacci
        elif choice == "2":
            try:
                n = int(input("Enter the number of terms: "))

                if n <= 0:
                    print("Please enter a positive integer.")
                else:
                    print("Fibonacci sequence:")
                    for i in range(n):
                        print(fibonacci(i), end=" ")

                    print()

            except ValueError:
                print("Invalid input. Please enter an integer.")

        # Summation
        elif choice == "3":
            try:
                n = int(input("Enter a positive integer: "))

                if n < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Sum from 1 to {n} is {sum_numbers(n)}")

            except ValueError:
                print("Invalid input. Please enter an integer.")

        # Recursive Search
        elif choice == "4":
            try:
                numbers = input(
                    "Enter numbers separated by spaces: "
                ).split()

                items = [int(num) for num in numbers]

                target = int(input("Enter number to search: "))

                if search(items, target):
                    print(f"{target} was found in the list.")
                else:
                    print(f"{target} was not found in the list.")

            except ValueError:
                print("Invalid input. Please enter numbers only.")

        # Exit
        elif choice == "5":
            print("Thank you for using Recursion Toolkit!")
            break

        # Invalid menu choice
        else:
            print("Invalid choice. Please select from 1 to 5.")


# Run the program

if __name__ == "__main__":
    main()