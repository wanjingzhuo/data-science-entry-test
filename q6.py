def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """

    # Loop to check each value in lst until find the first negative number
    index = 0
    while index < len(lst):     
        # Check for negative number
        if lst[index] < 0:
            # Found the first negative number and return its value
            return lst[index]
        index += 1

    # Did not find any negative number after loop finish
    return "No negatives"


# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

print(find_first_negative([3, 5, -1, 7, -2, 8]))
print(find_first_negative([2, 10, 7, 0]))
