def is_prime(num):
    if num <2:
        return 'please your number is negative '
    for digit in range(2, num):
        if num % digit == 0:
            return False
    return True

num = 11
if is_prime(num):
    print(f'{num} This number is prime')
else:
    print(f'{num} This is not prime number')