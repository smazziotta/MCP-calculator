#!/usr/bin/env python3
"""
Even simpler manual test of calculator functions.
This tests the core calculator logic without MCP protocol.
"""

import math


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed"
    return a / b

def power(base, exponent):
    return base ** exponent

def sqrt(number):
    if number < 0:
        return "Error: Cannot calculate square root of negative number"
    return math.sqrt(number)


def main():
    """Test all calculator functions."""
    print("Calculator Test Results:")
    print("-" * 30)
    
    # Test basic operations
    print(f"5 + 3 = {add(5, 3)}")
    print(f"10 - 4 = {subtract(10, 4)}")
    print(f"6 × 7 = {multiply(6, 7)}")
    print(f"15 ÷ 3 = {divide(15, 3)}")
    print(f"2^8 = {power(2, 8)}")
    print(f"√64 = {sqrt(64)}")
    
    # Test error cases
    print(f"10 ÷ 0 = {divide(10, 0)}")
    print(f"√(-4) = {sqrt(-4)}")


if __name__ == "__main__":
    main()