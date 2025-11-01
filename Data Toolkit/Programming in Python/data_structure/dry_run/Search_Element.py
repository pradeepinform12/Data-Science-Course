#6.write a program How To Search an Element in a List
def search_element(lst, target):
    if target in lst:
        return True
    else:
        return False

list_1 = [1,2,3,4,2,6,5,6,7,9]
target = 77
if search_element(list_1, target):
    print(f'This element in this list {target}')
else:
    print(f'This is not element in this list {target}')

