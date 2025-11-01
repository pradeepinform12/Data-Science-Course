# Method 3: By traversing the entire list
arr = [543, 321,1000, 643, 34, 523]

def Method3(arr):  
    a = arr[0]  
    b = arr[0]  
    for i in range(len(arr)):  
        if arr[i] > a:  
            a = arr[i]  
  
    for i in range(len(arr)):  
        if arr[i] > b and arr[i] != a:
            b = arr[i]
  
    return b
    
x = Method3(arr)
print("The second largest element in the list is", x)
