"""
Practice Problem: 
Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop.

Exercise Purpose: 
This exercise explores “Mathematical Accumulation.” A factorial (e.g., 5! = 5*4*3*2*1) 
requires you to maintain a running product across multiple iterations, which is a core pattern in scientific computing.
"""

from math import factorial

def get_a_number(): 
    while True:
        try:
            a_number = int(input("Input and integer 1 through 100: ")) # request user input and attempt conversion to an integer
        except ValueError: 
            print("Inputs require a whole number integer between 1 and 100. Try Again") # Inform the user of invalid input
            continue # skip the rest of the loop and return to the top of the loop
        if 0 < a_number < 101: # assuming user input is an integer, validate the value is between 1 and 100
            return a_number # if within the acceptable values, return the character_count
        print("Inputs require a whole number integer between 1 an 100. Try Again") # inform the user of the input requriements.

def iterative_factorial(integer):
    accumulation = 1
    for index in range(1, integer + 1):
        accumulation *= index
    return(accumulation)


if __name__ == '__main__':

    user_input = get_a_number()
    local_factorial = iterative_factorial(user_input)
    print(f"The result of the for loop is {local_factorial}.")
    built_in_factorial = factorial(user_input)
    print(f"The result of the built-in function is {built_in_factorial}")
