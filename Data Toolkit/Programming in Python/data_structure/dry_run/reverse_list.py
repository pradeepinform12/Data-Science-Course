#7.write a program  How To Reverse a List
def reverse_list(lst):
    rev=lst[::-1]
    return rev

list_1 = [1,2,3,4,5]
revers=reverse_list(list_1)
print(revers)