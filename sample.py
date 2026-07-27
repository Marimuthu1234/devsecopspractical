#!/usr/bin/env python3

"""
Sample Python Program
Author: Test User
Purpose: Basic Python testing
"""

import platform
import datetime


def greet(name):
    """Return a greeting message."""
    return f"Hello, {name}! Welcome to Python."


def add(a, b):
    """Add two numbers."""
    return a + b


def system_info():
    """Print system information."""
    print("Operating System :", platform.system())
    print("OS Version       :", platform.release())
    print("Python Version   :", platform.python_version())
    print("Current Time     :", datetime.datetime.now())


def main():
    print("=" * 40)
    print("Sample Python Program")
    print("=" * 40)

    name = input("Enter your name: ")

    print(greet(name))

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    print(f"Addition Result: {add(num1, num2)}")

    print("\nSystem Information")
    system_info()

    print("\nProgram completed successfully.")
print("\nProgram updating with sub function.")
print("\nProgram updating with Matrix function.")



if __name__ == "__main__":
    main()