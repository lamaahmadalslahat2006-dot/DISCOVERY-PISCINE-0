#!/usr/bin/env python3
import sys


def to_number(text):
    try:
        return int(text)
    except ValueError:
        pass
    try:
        return float(text)
    except ValueError:
        print("Error: please enter a valid number.")
        sys.exit(1)


def show(n):
    if isinstance(n, float) and n.is_integer():
        return str(int(n))
    return str(n)


a = to_number(input("Give me the first number: "))
b = to_number(input("Give me the second number: "))

print("Thank you!")
print(f"{show(a)} + {show(b)} = {show(a + b)}")
print(f"{show(a)} - {show(b)} = {show(a - b)}")
if b == 0:
    print(f"{show(a)} / {show(b)} = undefined (division by zero)")
else:
    print(f"{show(a)} / {show(b)} = {show(a / b)}")
print(f"{show(a)} * {show(b)} = {show(a * b)}")
