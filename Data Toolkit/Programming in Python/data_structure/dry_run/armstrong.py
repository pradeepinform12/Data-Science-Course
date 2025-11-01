#31.Python Program to Check If the Number is Armstrong or Not?
def armstrong_number(num):

    str_num = str(num)
    num_len = len(str_num)
    sum = 0 
    for digit in str_num:
        sum += int(digit)**num_len
    if sum == num:
        return f'this is armstrong number = {num}'
    else:
        return f'this is not armstrong number = {num}'

num = 153
print(armstrong_number(num))


def factorial_number(num):
	if num < 1:
		return 'please you should be number is greater than from one'
	result = 1
	for num in range(1, num+1):
		result *= num
	return result

num = 5
print(factorial_number(num))