# Joshua Soriano Rosario
# IV BSIT B
# P4
# 11/28/2026

# Division
def divide_numbers():
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        result = num1 / num2

    except ValueError:
        print("Invalid input. Please enter numbers only.")

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    else:
        print("Result:", result)

    finally:
        print("Division operation finished.")


# Open File
def open_file():
    try:
        filename = input("Enter the file name: ")

        file = open(filename, "r")
        content = file.read()
        file.close()

    except FileNotFoundError:
        print("File not found. Please check the file name.")

    else:
        print("\n===== FILE CONTENTS =====")
        print(content)

    finally:
        print("File operation finished.")


# Main Menu
def main():
    while True:
        print("\n===== EXCEPTIONS PROGRAM =====")
        print("Select Exceptionsns you wanna test")
        print("1. Divide Numbers")
        print("2. Open File")
        print("3. Exit")

        try:
            choice = int(input("Enter your choice: "))

        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        else:
            if choice == 1:
                divide_numbers()

            elif choice == 2:
                open_file()

            elif choice == 3:
                print("Thank you for using the program!")
                break

            else:
                print("Invalid choice. Please select from 1 to 3.")

        finally:
            print("Returning to menu...")

main()
