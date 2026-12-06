"""
Practice Problem: 
Write a function to remove characters from a string starting from index 0 up to n and return a new string.

Exercise Purpose: 
This exercise demonstrates how to truncate data strings, a common data-cleaning task.

Given Input:
"""

def get_test_string():

    while True: 
        test_string = input("Input a string no less than six characters: ") # Request user input
        if len(test_string) >= 6: # validate a minimum length of the test string
            return(test_string) # return the variable.
        else:
            print("Insufficient Length, please try again.") # Inform the user of invalid input

def get_character_count(): 
    while True:
        try:
            character_count = int(input("Input and integer 1 through 5: ")) # request user input and attempt conversion to an integer
        except ValueError: 
            print("Inputs require a whole number integer between 1 an 5. Try Again") # Inform the user of invalid input
            continue # skip the rest of the loop and return to the top of the loop
        if 0 < character_count < 6: # assuming user input is an integer, validate the value is between 1 and 5
            return character_count # if within the acceptable values, return the character_count
        print("Inputs require a whole number integer between 1 an 5. Try Again") # inform the user of the input requriements.
        
if __name__ == '__main__'  :

    test_string = get_test_string()
    character_count = get_character_count()
    print(test_string[character_count:])



        