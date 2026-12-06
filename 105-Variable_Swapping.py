"""
Exercise 5. In-Place Variable Swapping

Practice Problem: 
Write a program to swap the values of two variables, a and b, without using a third temporary variable.

Exercise Purpose: 
This exercise will help you learn about memory efficiency and Python’s special tuple unpacking feature. 
In other languages like C or Java, you need a temporary variable to swap values safely. 
In Python, you can swap values in one line without risking data loss.
"""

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

if __name__=='__main__':

    a = get_a_number()
    b = get_a_number()
    print(f"a: {a} and b: {b}")
    print("Swapping")
    a,b= b,a
    print(f"a is now: {a} and b is now: {b}")

