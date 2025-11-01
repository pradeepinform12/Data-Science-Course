import heapq

arr = [10, 30, 20, 5, 15]
heapq.heapify(arr)  # Min Heap banata hai

print("Min Heap:", arr)
heapq.heappush(arr, 2)  # Insert
print("After Insert:", arr)
print("Extract Min:", heapq.heappop(arr))  # Remove Min
