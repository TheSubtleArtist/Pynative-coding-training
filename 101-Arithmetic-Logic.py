
"""
Practice Problem: Write a Python function that accepts two integer numbers. 
If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.

Exercise Purpose: 
Learn basic control flow and the use of if-else statements. 
Understand how code decisions change output based on a mathematical threshold.
"""

import math
check = 1000

if __name__=='__main__'  :

    nums_list = []
    while len(nums_list) < 2:
        
        try:
            num_input = int(input("Enter an integer: "))
            nums_list.append(num_input)
        except ValueError:
            print("Not an Integer. Please Try Again")

    list_product = math.prod(nums_list)


    if math.prod(nums_list) <= check:
        print("The product of the numbers is: ", math.prod(nums_list))
    else:
        print("The sum of of the numbers is: ", sum(nums_list))

    
