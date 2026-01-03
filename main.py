from utils import factorial, is_even, is_prime, sum_of_digits


def show_menu():
    print("\nNumber Tools")
    print("1. check even or odd")
    print("2. calculate factorial")
    print("3. check prime number")
    print("4. sum of digits")
    print("0. exit")


def get_integer_input():
    """
    Safely get an integer from user input.
    """
    try:
        return int(input("Enter a number :"))
    except ValueError:
        raise ValueError("Invalid input. Please enter an inteager.")


def main():
    while True:
        show_menu()
        choice = input("choose an option:").strip()
        if choice == "0":
            print("Goodbye!")
            break
        try:
            number = get_integer_input()

            if choice == "1":
                print("Even" if is_even(number) else "Odd")
            elif choice == "2":
                print("Factorial:", factorial(number))
            elif choice == "3":
                print("Primre" if is_prime(number) else "Not Prime")
            elif choice == "4":
                print("Sum of digits:", sum_of_digits(number))
            else:
                print("Invalid choice. Please try again.")

        except ValueError as error:
            print("error:", error)


if __name__ == "__main__":
    main()
