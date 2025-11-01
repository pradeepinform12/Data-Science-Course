#write a program fabonacci serise
def fabonacci_serise(num):
    a,b = 0,1
    for num in range(num):
        print(a)
        a,b = b,a+b
num = 10
fabonacci_serise(num)