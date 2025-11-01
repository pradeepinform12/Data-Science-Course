#41.Python Program to Print all Prime Numbers in an Interval
def all_prime_number(num):
    for i in range(num):
        if i >1:
            for j in range(2,i):
                if i%j==0:
                    break
            else:
                print(i)

num = 100
all_prime_number(num)