def duplicate_element(arr):
    duplicate = []
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] == arr[j]:
                if arr[i] not in duplicate:
                    duplicate.append(arr[i])
    return duplicate


lst = [1,2,3,4,5,6,5,8,7,8,9,5,6,4,2,1]
print(lst)
print(duplicate_element(lst))

def reverse_string(input):
    rev_word = ''
    for char in input:
        rev_word = char + rev_word
    return rev_word

def reverses_words(input_words):
    rev_words = []
    split_words = input_words.split()
    for char in split_words:
        rev_words.append(reverse_string(char))
    return ' '.join(rev_words)

input_words = 'hello word'
print(reverses_words(input_words))


def first_capitalize_latter(input_str):
    capital_first_word = []
    word = input_str.split()
    for char in word:
        capital_first_word.append(char[0].upper() + char[1:])
    return ' '.join(capital_first_word)

input_str = 'hello world'
print(first_capitalize_latter(input_str))


# Python Program to Find Armstrong Number in an Interval
def armstrong_number(num):
    convert_string = str(num)
    sum = 0
    for digit in convert_string:
        sum += int(digit)**3
    return sum

num = 157
result = armstrong_number(num)
if num == result:
    print(f'{num} This is armstrong number')
else:
    print(f'{num} this is not armstrong number')

# write a program fabonacci serise
def fabonacci_serise(num):
    fib_list = []
    a,b = 0,1
    for i in range(num):
        fib_list.append(a)
        a,b = b,a+b
    return fib_list

num = 10
print(fabonacci_serise(num))

#23.write a program Check String is Palindrome or Not
def palindrome_string(input_str):
    rev_str = ''
    for char in input_str:
        rev_str = char + rev_str
    return rev_str
input_str = 'miam'
result = palindrome_string(input_str)
if input_str == result:
    print(f'{input_str} This is palindrom string')
else:
    print(f'{input_str} This is not palindrome string')



#6.write a program How To Search an Element in a List
def search_element(lst, target):
    for i in range(len(lst)):
        if target == lst[i]:
            return i
    return -1

lst = [1,2,3,4,5,67,8]
target = 9
result = search_element(lst, target)
if result != -1:
    print(f'{target} this num is in the list')
else:
    print(f'{target} this number is not in the list')

# star partten
num = 5
for i in range(1, num+1):
    for j in range(i):
        print('*',end=' ')
    print()

#==========================
num = 6
for i in range(1, num+1):
    for j in range(i):
        print(j+1, end= ' ')
    print()


print('====================================================Multiply all number in list ==================================================')
#multiply number in list
def multiply_number(lst):
    multiply_no = 1
    for digit in lst:
        multiply_no = multiply_no * digit
    return multiply_no

lst = [1,2,3,4]
print(multiply_number(lst))
print('==================================================================================================================================')

def small_larg(lst):
    small = larg = lst[0]
    for num in lst:
        if num < small:
            small = num
        if num > larg:
            larg = num
    return small, larg

lst1 = [1,2,3,44,5,66,22]
result = list(small_larg(lst1))
print(result)