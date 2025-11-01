def fibonacci(num):
    fib_list = []
    a,b = 0,1
    for i in range(num):
        fib_list.append(a)
        a,b=b,a+b
    return fib_list

num = 10
result = fibonacci(num)
print(result)  


