import numpy as np

# a=[1,2,3,4,5,6,7,8,9]
# b=np.array(a)
# print(b)


# arr = np.array([1, 2, 3, 4])
# print(arr)
# print(type(arr))


# import numpy as np
# arr = np.array([1, 2, 3, 4])
# print(arr)

# lst = [1,2,3,4,5,6,7,8,9]
# result = [x+10 for x in lst]
# print(result)





arr = np.array([1, 2, 3, 4,5,6,7,8,9])
print(arr)
print(arr.dtype)

print(arr.ndim)
print(arr.shape)
b = arr.reshape(3,3)
print(b)






####                        Indexing and Slicing                      ######
# arr = np.array([10,20,30,40])
# print(arr[3])
# print(arr[1:3])
# matrix = np.arange(1,13).reshape(3,4)
# print(matrix)

# # print(matrix[2])  
# print(matrix[:,2])

####                        Array Operations                      ######

# a = [[1,2,3],[4,5,6],[7,8,9]]

# matrix = np.array(a)
# print(ma.ndim)
# print(matrix ** 10)

####                        Broadcasting Example                      ######
# a = np.array([1,2,3,4,5,6,7])
# b = np.array([10,20,30,40,50,60,70])
# print(a**b)


######                          Basic Array Creation Functions                      ######
# np.zeros((3,3))
# np.ones((2,4))
# np.full((2,2), 7)
# np.eye(3)
# np.linspace(0,1,5)


# a = np.array([1,2,3,4,5,5,6,7,8,9])
# b = a.reshape(5,2)
# print(b)


# a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# b = a.reshape(2,3,2)
# print(b)



# a = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# b = a.copy()
# a[1:5]=20
# print(a)
# print(b)



# a = np.array([1,2,3,4,5,6])
# for i in a:
#     print(i)


# a = np.array([[1,2,3,4,5,6],[12,2,3,43,3,3]])

# for x in np.nditer(a):
#     print(x)
       

# a = np.array([[1,2,3],[4,5,6],[7,8,9]])
# for b in np.nditer(a):       
#     print(b)



#                    np.where() — Condition based selection                    ##  
# 
# 
# 
# #                
# arr = np.array([10, 3, 15, 2])
# wrr = np.where(arr > 5 , "hiher","minner")
# print(wrr)
# result = np.where(arr > 5, "High", "Low")
# print(result)



#                          np.clip() — Limit values to range       ###




# arr = np.array([10,50,120])

# print(np.clip(arr, 0, 50))  # Values below 0 become 0, above 50 become 50



# a = np.array([1,2,3,4,5,6,7,8,9,10])

# index = np.searchsorted(a, 7)
# print(index)

#####          np.searchsorted() — Find indices to insert elements to maintain order               ######

# a = np.array([0, 18, 30, 50, 100])  
# b = np.array([12, 22, 35, 50, 70])

# c = np.searchsorted(a, b, side="right") - 1
# print(c)

# #####             Creating a 3D NumPy Array               ######
# list1= [[[10,20,30],[40,50,60]],[[70,80,90],[34,56,78]]]
# array1=np.array(list1)
# print(array1)
# print(array1.shape)




###         Reshaping arrays       ####
# arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])

# newarr = arr.reshape(4, 3)

# print(newarr)


######       Filtering Arrays        ######


# arr = np.array([41, 42, 43, 44])

# x = [True, False, True, False]

# newarr = arr[x]

# print(newarr)




# arr = np.array([41, 42, 43, 44])

# filter_arr = []

# for element in arr:
#   if element > 42:
#     filter_arr.append(True)
#   else:
#     filter_arr.append(False)

# newarr = arr[filter_arr]

# print(filter_arr)
# print(newarr)




# import numpy as np
# a = np.array([2,6,9,8],
#              [2,3,5,6])
# print(a)


# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])

# print(a + b) 

# print(a.ndim)   # number of dimensions
# print(a.shape)  # rows, columns
# print(a.size)   # total elements
# print(a.dtype)  # data type

# print(a.ndim)   # number of dimensions
# print(a.shape)  # rows, columns
# print(a.size)   # total elements
# print(a.dtype)  # data type
