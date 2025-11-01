def banary_Search(arr, x, low, high):
    if high >= low:
        mid = low + (high - low)//2
        if x == arr[mid]:
            return mid
        elif x > arr[mid]:
            return banary_Search(arr, x, mid+1, high)
        else:
            return banary_Search(arr, x, low, mid-1)
    else:
        return -1

lst = [1,2,3,4,5,6,7,8,9]
x = 15
result = banary_Search(lst, x, 0, len(lst)-1)
if result != -1:
    print(f'element is present in list = {x}')
else:
    print(f'element is not present in list = {x}')