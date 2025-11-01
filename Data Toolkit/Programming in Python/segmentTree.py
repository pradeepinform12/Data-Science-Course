# Build Segment Tree function
def build(arr, tree, node, start, end):
    # agar start == end hai matlab sirf ek element bacha hai (leaf node)
    if start == end:
        tree[node] = arr[start]   # tree ke node me wo element store kar do
    else:
        # beech ka index nikal lo
        mid = (start + end) // 2
        # left child build karo (index = 2*node)
        build(arr, tree, 2*node, start, mid)
        # right child build karo (index = 2*node+1)
        build(arr, tree, 2*node+1, mid+1, end)
        # parent node = left child + right child
        tree[node] = tree[2*node] + tree[2*node+1]
# Range Sum Query function
def query(tree, node, start, end, l, r):
    # Case 1: agar query wala range completely bahar hai
    if r < start or end < l:
        return 0   # iska contribution 0 hoga
    # Case 2: agar query wala range poora iss node ke andar hai
    if l <= start and end <= r:
        return tree[node]   # poora value return kar do
    # Case 3: partial overlap -> left aur right dono side check karna padega
    mid = (start + end) // 2
    # left child pe query
    left = query(tree, 2*node, start, mid, l, r)
    # right child pe query
    right = query(tree, 2*node+1, mid+1, end, l, r)
    # dono ka sum return karo
    return left + right
# Input array
arr = [1, 3, 5, 7, 9, 11]   # given array
n = len(arr)                # array ka size
tree = [0] * (4*n)          # segment tree ka size 4*n lete hain safe ke liye
# segment tree build karna
build(arr, tree, 1, 0, n-1)
# query: range [1,3] ka sum nikalna
print("Sum of range [1,3]:", query(tree, 1, 0, n-1, 1, 3))
