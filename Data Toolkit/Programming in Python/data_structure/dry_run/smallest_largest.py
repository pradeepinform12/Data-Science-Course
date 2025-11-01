# Function to find the smallest and largest numbers in a list
def find_smallest_largest(lst):
    if not lst:
        return "The list is empty."

    # Initialize the smallest and largest variables
    smallest = largest = lst[0]
    
    for num in lst:
        if num < smallest:
            smallest = num  # Update smallest if current number is smaller
        if num > largest:
            largest = num  # Update largest if current number is larger
    
    return smallest, largest

# Example usage
my_list = [10, 20, 4, 45, 99, -1, 0]
smallest, largest = find_smallest_largest(my_list)

print(f"The smallest number in the list is: {smallest}")
print(f"The largest number in the list is: {largest}")
