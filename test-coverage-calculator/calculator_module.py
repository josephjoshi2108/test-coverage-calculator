"""
Hypothetical calculator module used for test coverage simulation.

Each function includes simple statements and branches so that the
coverage_calculator.py script can simulate statement and branch coverage.
"""


def add(a, b):
    # S1
    result = a + b

    # S2
    return result


def subtract(a, b):
    # S3
    result = a - b

    # S4
    return result


def multiply(a, b):
    # S5
    result = a * b

    # S6
    return result


def divide(a, b):
    # S7
    if b == 0:
        # S8
        return "Cannot divide by zero"
    else:
        # S9
        result = a / b

        # S10
        return result


def check_number_type(number):
    # S11
    if number > 0:
        # S12
        return "Positive"
    elif number < 0:
        # S13
        return "Negative"
    else:
        # S14
        return "Zero"