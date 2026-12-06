"""
Practice Problem: 
Iterate through the first 10 numbers (0–9). 
In each iteration, print the current number, the previous number, and their sum.

Exercise Purpose: 
This exercise teaches “State Tracking.” 
In programming, you often need to remember a value from a previous loop iteration to calculate results in the current one. 
This is the basis for algorithms like Fibonacci sequences or running totals.
"""

if __name__ == '__main__'  :


    nums_list = list(range(10)) # Create the list 

    print(f"The current number is: {nums_list[0]}\n") # print the [0] position since there is not predecesor

    for previous, current in zip(nums_list, nums_list[1:]): # Generte an iterator containing tuples based in the original nums_list, and nums_list starting and position 1
            print(f"The previous number is: {nums_list[previous]}") # print the value of the first position in the current tuple
            print(f"The current number is: {nums_list[current]}") # print the value of the second position in the current tuple
            print(f"The sum of the numbers is: {nums_list[previous] + nums_list[current]}", '\n') # sum the values in the current iterator

        

