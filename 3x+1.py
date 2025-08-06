# Collatz Conjecture
# It is based on the famous unsolved mathematical problem called the "Collatz Conjecture".
"""
This program takes a number from the user and applies the Collatz Conjecture until the number becomes 1.

Rules:
If the number is even → divide it by 2  
If the number is odd → multiply by 3 and add 1  

The program repeats these steps until the number reaches 1.
"""

while True:
    number=int(input("Enter a positive integer:"))
    while number!=1:
        if number%2==0:
            number=number/2
            print(number)
        else:
            number=3*number+1
            print(number)
