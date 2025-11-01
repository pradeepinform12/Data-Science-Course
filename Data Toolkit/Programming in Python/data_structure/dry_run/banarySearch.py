def banarySearch(array,x,low,high):
    if high>=low:
        mid = low+(high-low)//2
        if x == array[mid]:
            return mid
        elif x > array[mid]:
            return banarySearch(array, x, mid+1, high)
        else:
            return banarySearch(array, x, low, mid-1)
    else:
        return -1


array = [3,4,5,6,7,8,9]
x = 11
result = banarySearch(array, x, 0, len(array)-1)
if result !=-1:
    print('yes')
else:
    print('No')