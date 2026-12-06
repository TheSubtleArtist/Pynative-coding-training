"""
Practice Problem: 
Given an input string, display only those characters which are present at an even index number in given string.

Exercise Purpose: 
Understand how data is stored in memory using zero-based indexing. 
In most languages, the first character is at position 0, the second at 1, and so on. 
Mastering indexing is vital for data parsing.
"""

if __name__ == '__main__'  :

    while True:
        x = input("Input a string no less than six characters: ").strip()
        if (len(x)) >= 6:
            break
        print("Insufficient Length, please try again.")

    for i in range(0, len(x), 2):
        print(x[i], end="")