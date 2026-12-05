
# Joshua Soriano Rosario
# IV BSIT B
# P6 
# December 5, 2026


# Base case: If n is 0 or 1, return 1.
# Recursive call: Multiply n by factorial of n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Base case: If n is 0, return 0. If n is 1, return 1.
# Recursive call: Add the previous two Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Base case: If n is 0, return 0.
# Recursive call: Add n to the sum of numbers from 1 to n - 1.
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Base case: If the list is empty, return False.
# Recursive call: Search the remaining items in the list.
def search(items, target):
    if len(items) == 0:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Main menu
def main():
    while True:
        print("\n===== RECURSION TOOLKIT =====")
        print("[1] Factorial")
        print("[2] Fibonacci")
        print("[3] Sum of Numbers")
        print("[4] Search in a List")
        print("[5] Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n--- FACTORIAL ---")
            print("Instruction: Enter a whole number starting from 0.")
            print("Example: 5 will calculate 5 x 4 x 3 x 2 x 1.")

            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Factorial:", factorial(number))

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "2":
            print("\n--- FIBONACCI ---")
            print("Instruction: Enter how many terms you want to display.")
            print("Example: 6 will display 0, 1, 1, 2, 3, 5.")

            try:
                number = int(input("Enter the number of terms: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Fibonacci Sequence:")

                    for i in range(number):
                        print(fibonacci(i), end=" ")

                    print()

                    if number > 0:
                        print("Nth Fibonacci Number:", fibonacci(number - 1))

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "3":
            print("\n--- SUM OF NUMBERS ---")
            print("Instruction: Enter a non-negative whole number.")
            print("Example: 5 will calculate 1 + 2 + 3 + 4 + 5.")

            try:
                number = int(input("Enter a number: "))

                if number < 0:
                    print("Please enter a non-negative number.")
                else:
                    print("Sum:", sum_numbers(number))

            except ValueError:
                print("Invalid input. Please enter a whole number.")

        elif choice == "4":
            print("\n--- SEARCH IN A LIST ---")
            print("Instruction: Enter words or numbers separated by commas.")
            print("Example: apple, banana, mango")
            print("Then enter the exact item you want to search for.")

            items = input("Enter list items: ").split(",")
            items = [item.strip() for item in items]

            target = input("Enter the item to search: ").strip()

            if search(items, target):
                print(target, "was found in the list.")
            else:
                print(target, "was not found in the list.")

        elif choice == "5":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice. Please try again.")


main()
