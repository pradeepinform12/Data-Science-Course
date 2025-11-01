# Python Program to Find Armstrong Number in an Interval
def is_armstrong_number(num):
    num_str = str(num)
    num_digits = len(num_str)
    sum_of_powers = sum(int(digit) ** num_digits for digit in num_str)
    return sum_of_powers == num

def find_armstrong_numbers(start, end):
    armstrong_numbers = []
    for num in range(start, end + 1):
        if is_armstrong_number(num):
            armstrong_numbers.append(num)
    return armstrong_numbers

# Example usage:
start_interval = int(input("Enter the start of the interval: "))
end_interval = int(input("Enter the end of the interval: "))

armstrong_numbers = find_armstrong_numbers(start_interval, end_interval)
print(f"Armstrong numbers between {start_interval} and {end_interval} are: {armstrong_numbers}")
