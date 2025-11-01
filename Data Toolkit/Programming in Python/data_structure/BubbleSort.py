def bubble_Search(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]


lst = [1,5,7,9,8,9,47,5,8,6]
print(lst)
bubble_Search(lst)
print(lst)


