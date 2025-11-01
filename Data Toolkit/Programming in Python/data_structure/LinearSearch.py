def linear_search(arr, target_value):
    length = len(arr)
    for index in range(length):
        if target_value == arr[index]:
            return index
    return -1

lst = [15,14,18,16,19,99,55,88,77]
target = 15
result = linear_search(lst, target)
if result != -1 :
    print(f'This {target} is present in list')
else:
    print(f'This {target} is not present in list')
