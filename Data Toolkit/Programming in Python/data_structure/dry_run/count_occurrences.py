#8.write a program how to Count Occurrences of an element in a List
def count_occurrences(lst, element):
    count = 0
    for item in lst:
        if item == element:
            count +=1
    return count

list_1 = [1,2,2,4,5,4,5,5,7,8,7,8,7,9,5,8,6,8,5,8]
element = 7
print(count_occurrences(list_1, element))