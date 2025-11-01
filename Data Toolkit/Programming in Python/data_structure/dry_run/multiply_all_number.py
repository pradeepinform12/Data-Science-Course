#9.write a program how to Multiply All Numbers in the List
def muliply_all_number(lst):
    result = 1
    for i in lst:
        result = result *i
    return result

list_1 = [2,3,4,5]
m=muliply_all_number(list_1)
print(m)