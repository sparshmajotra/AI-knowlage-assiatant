import numpy as np
# l=[12,10,9,29,20,15,21,30]
# b=[]
# for i in l:
#     if i%5==0 and i%10==0:
#         b.append(i)
# c=np.array(b)
# print(c)

# a = ([2,3,5,6,7],[22,3,55,44,33])
# print(a[1][3])
# print(a[0][0:3])
# print(a[1][0:3])
# print(a[::-1])

# arr=([12,3,11,24,80,99,10,144,21])
# c=np.array(arr)
# v=c.reshape(9,1)
# print(v)


# l=[12,3,4,5,9,8]
# fac =[]
# for n in l:
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#     fac.append(fact)
# print(fac)


# l=np.array([12,3,4,5,9,8])
# for x in np.nditer(l):
#     print(x)

l=np.array([11,23,45,34,23,32])
for x,idx in np.ndenumerate(l):
    print(x,idx)

# l=np.array(['hello','hey','caroom',])
# for i in l:
#     b = i.upper()
#     print(b)





