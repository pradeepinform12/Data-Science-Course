#29.Python Count Lower Case, Upper Case, Digit and Special Characters in String 
# def count_lower_and_special(string):
#     lower_count = 0
#     upper_count = 0
#     digit_count = 0
#     special_count = 0

#     for char in string:
#         if char.islower():
#             lower_count +=1
#         elif char.isupper():
#             upper_count +=1
#         elif char.isdigit():
#             digit_count +=1
#         else:
#             special_count +=1
#     return lower_count,upper_count,digit_count,special_count

# string = 'dijakjdijfkej!@#$1524*/-++233'
# lower, upper, digit, special = count_lower_and_special(string)
# print(f'This character is lower case = {lower}')
# print(f'This character is upper case = {upper}')
# print(f'This character is digit = {digit}')
# print(f'This character is digit = {special}')

def is_armstrong(num):
    num_str = str(num)
    n = len(num_str)
    sum = 0
    for digit in num_str:
        sum += int(digit)**n
    return sum == num

def find_armstrong_in_interval(start, end):
    armstrong_numbers = []
    for num in range(start, end + 1):
        if is_armstrong(num):
            armstrong_numbers.append(num)
    return armstrong_numbers

# Example usage
start = int(input("Enter the start of the interval: "))
end = int(input("Enter the end of the interval: "))

armstrong_numbers = find_armstrong_in_interval(start, end)

print(f"Armstrong numbers between {start} and {end} are: {armstrong_numbers}")
