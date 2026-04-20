# import numpy as np
# a = np.array([0,1,2,3,4,5,6,7,8,9,10,11])
# v=np.mean(a)
# print(v)

# z = np.median(a)
# print(z)

# q = np.sum(a)
# print(q)

# e=np.sqrt(a)
# t=np.rint(e)
# print(t)

# f=np.cbrt(a)
# h=np.ceil(f)
# print(h)

# Q1
# arr = np.array([10, 3, 15, 2, 7, 8, 25, 30])
# print (arr)

# Q2

#create  a 3X3 identity matrix

# arr = np.array([2,3,4,5,6,7,8,9,10])
# mat = np.reshape(arr,(3,3))
# print(mat)

# 8x8  matrix

# arr = np.array(range(1,65))
# mat = np.reshape(arr,(8,8))
# print(mat)

# arr = np.array([1,2,3,4,5,6,7,8,9,10,11,12])
# b = np.sort(arr)[::-1]
# print(b)



# # 0    1   5

# zeros = np.full(10,0)
# ones = np.full(10,1)  
# fives = np.full(10,5)
# print(zeros)
# print(ones)     
# print(fives)
# print (zeros, ones, fives)



# arr = np.array([10, 3, 15, 2, 7, 8, 25, 30])
# brr = np.array([21,54,68,644,22,77,55,44,])
# crr = np.prod(arr)
# drr =np.prod(brr)
# print(crr*drr)





# arr = np.array(range(12,39))
# print(arr)


# a = np.array([54,864,65484,255,65,77,75754,54,42,54454,544,4466565536,64,4465126549,22465446416484521,454,51,5245211654])h 
# b = a[a % 2 == 0]
# print(b)


# import numpy as np
# matrix = np.random.randint(1, 100, size=(10, 10))
# print( matrix)


# column_sum = np.sum(matrix, axis=0)
# print("\nSum of each column:\n", column_sum)


# row_sum = np.sum(matrix, axis=1)
# max_row_index = np.argmax(row_sum)

# print("\nSum of each row:\n", row_sum)
# print("\nRow with maximum sum (index):", max_row_index)
# print("Row values:", matrix[max_row_index])

# arr=np.array([3,4,3,5,6,7,35,14,16,5,18])
# b=[]
# for i in arr:
#     if i%2==0:
#         b.append(i)
# c=np.array(b)
# print(c)


# a = aarr[arr < 7]
# print(a)

# Filter -> to print only specific elements on which condition applied gets true 

# arr=np.array([21,79,644,13,2,1,19,28,15,28,84,7643323467898763])
# b=[]
# for i in arr:
#     if i%2!=0:
#      b.append(i)
# c=np.array(b)
# print(c)

a =[]
arr=np.array(['Sparsh','JATIN','Gulshan'])
for i in arr:
   if i == i.upper():
      a.append(i)
c=np.array(a)
print(c)

# aa=['Hello','Hey','Great','Gettin','Sparsh']
# l = ['a','e','i','o','u']
# a=np.array(aa)
# for i in a:
#    count=0

#    for j in i:
#         if j in l:
#             count+=1
#    print(f'no. of vowel in {i}:{count}')
   

#assignment op -> basic math operators 
# a =12 
# b = 22
# b+=a
# print(b) #b=34

# #special op 
# identity op -> is, is not 
#membership op -> in , not in 
# 234567
# a = "Hello"
# b = "Hii"
# print("j" not in b)

# simple interest of a p =100000, r = 12, t = 3

# ci = p*((1+r/100)**t)-p



# A list stores multiple values in a single variable.

# ✅ Properties

# Ordered

# Mutable (changeable)

# Allows duplicates

# Indexed

# ✍ Syntax
# numbers = [10, 20, 30, 40]

# 🔍 Example

# fruits = ["apple", "banana", "apple"]
# fruits[1] = "mango"
# print(fruits)

# Tuple (Read-Only List)
# 📌 Definition

# A tuple is like a list but cannot be changed.

# ✅ Properties

# Ordered

# Immutable

# Allows duplicates

# Indexed

# ✍ Syntax
# data = (10, 20, 30)

# 🔍 Example
# colors = ("red", "green", "blue")
# print(colors[0])


# ❌ This will cause error:

# colors[0] = "yellow"




# c = {1,2,3,4,6,7,8,9}    # set 
# d= {
#     "name" : "sparsh",    # dictonery 
#     "age " : 56
# }



a = [6,7,8,9,1,2,3,4]  # list
a.append(89)
a.insert(0,5)
a.clear()
a.pop(2)
a.remove(8)
a.count()
a.sort()
a.reverse()
print(a)


# b = (1,2,3,4,6,7,8,9)   # tuple
# print(b)


# c = {56,8,569,545,1,2,2,3,4,4,6,6,7,8,9} # set
# print(c)