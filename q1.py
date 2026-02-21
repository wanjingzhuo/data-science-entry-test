def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """

    # Check if both are numeric
    if isinstance(x, (int, float)) and isinstance(y, (int, float)):
        # Swap using only x and y
        x, y = y, x
        # Print swapped values
        print(f"{x}, {y}")
    else:
        return -1

    
# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17
result1 = swap("Apple", 10)
print(result1)
swap(9, 17)
