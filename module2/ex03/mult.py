#!/usr/bin/env python3

firstn = int(input("Enter the first number:"))
secondn = int (input("Enter the second number:"))

n = firstn*secondn

print(firstn, "x",secondn , "=" , n )

if n > 0:
    print("This result is positive.")
elif n < 0:
    print("This result is negative.")
else:
    print("This result is positive and negative.")