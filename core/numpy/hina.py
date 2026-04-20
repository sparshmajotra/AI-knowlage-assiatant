import numpy as np
# list1= [10,20,30,40]
# array1=np.array(list1)
# print(array1.size)


# import numpy as np
# list1= [10,20,30,40]
# array1=np.array(list1)
# print(array1.ndim)




# import numpy as np
# # list1= [[[10,20,30],[40,50,60]],[[70,80,90],[34,56,78]]]
# list1=[[1,2,3,4],[5,6,7,8]]
# array1=np.array(list1)
# print(array1)
# print(array1.reshape(4,2))


# import numpy as np
# list1= [[10,20,30],[40,50,60],[70,80,90]]
# array1=np.array(list1)
# print(array1)
# print(array1.dtype)


# nums = [10, 20, 30, 40, 50]
# print(nums[1:4])  # [20, 30, 40]
# print(nums[:3])   # [10, 20, 30]
# print(nums[::2])  # [10, 30, 50] (Step of 2)



# a = np.array([1,22,44,55,66,77,88,99])
# print(a[4])
# print(a[2:5])
# print(a[::3])

# a = np.array([[23,34,45,56,67], [22,43,65,45,67]])
# print(a[1,1:3])


# import numpy as np

# arr = np.array([10, 25, 13, 40, 7])

# result = np.where(arr >= 15)
# print(result)



# a=np.array([12,3,23,11,24,80,99,10,14,25])
# b = a.reshape(2,5)
# print(b)


# zeros = np.full(9,0)  # tp print same numbers
# b = zeros.reshape(3,3)
# print(b)


# arr = np.array([10, 3, 15, 2, 7, 8, 25, 30])
# brr = np.array([21,54,68,644,22,77,55,44,])
# crr = np.prod(arr)
# drr =np.prod(brr)
# # print(crr*drr)
# y = np.cumsum(arr)
# print(y)
# aa = np.sum(arr)
# # bb = np.max(arr)
# # cc = np.min(arr)
# print(aa)
# e = np.cumprod(arr)
# print(e)

# import numpy as np
# matrix = np.random.randint(1, 100, size=(10,10))
# pro = np.sum(matrix, axis=0)
# print(pro)
# arr = np.array([1,2,3])
# arr + 10
# print(arr)


arr = np.array([10,20,30,40])
arr[arr > 20]
print(arr)
