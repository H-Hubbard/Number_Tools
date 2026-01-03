def is_even(number: int) -> bool:
    """
    check if a number is even.
    """
    return number % 2 == 0


def factorial(number: int) -> int:
    """
    calculate factorial of a non-negative integer.
    """
    if number < 0:
        raise ValueError("Factorial is not defined for negative numbers.")

    result = 1
    for i in range(1, number + 1):
        result *= i
    return result


def is_prime(number: int) -> bool:
    """
    check if a number is a prime number
    """
    if number <= 1:
        return False

    for i in range(2, int(number**0.5) + 1):
        if number % i == 0:
            return False

    return True


def sum_of_digits(number: int) -> int:
    """
    Calculate the sum of digits of an integer.
    """
    total = 0
    for i in str(abs(number)):
        total += int(i)

    return total
