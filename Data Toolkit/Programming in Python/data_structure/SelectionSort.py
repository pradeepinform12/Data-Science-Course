def Selection_Sort(arr):
    n = len(arr)
    for i in range(n):
        min_ind = i
        for j in range(i+1, n):
            if arr[j] < arr[min_ind]:
                min_ind = j
        arr[i], arr[min_ind] = arr[min_ind] , arr[i]
        
    

arr = [65,25,12,22,11]
print(f'Befor array = {arr}')
Selection_Sort(arr)
print(f'And After array = {arr}')