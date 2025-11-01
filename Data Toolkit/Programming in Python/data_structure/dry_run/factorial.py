def factorial(num):
    if num <= 1:
        return f'your number is less than..........your number is = {num}'
    result = 1
    for i in range(1,num+1):
        result = result * i
    return result

num = -25
print(factorial(num))

