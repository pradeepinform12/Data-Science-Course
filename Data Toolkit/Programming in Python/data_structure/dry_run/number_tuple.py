# test_tuple = ([5,6],[6,7,8,9],[3])
# #output = [5,6,6,7,8,9,3]
# result = ()

# for lst in test_tuple:
#     new_tuple = tuple(lst)
#     result = result + new_tuple
# print(result)


num_tuple1 = (10,2,3,5)
num_tuple2 = (3,6,4,3)
#output  (1000,64,81,125)
new_tuple = ()
for i in range(len(num_tuple1)):
    result =  num_tuple1[i]** num_tuple2[i]
    #print(type(result))
    new_tuple = new_tuple + result
print(new_tuple)

# result1 = {}
# resutl2 = []
# result3 = ()
# result4 = set()
# print(type(result1))
# print(type(resutl2))
# print(type(result3))
# print(type(result4))