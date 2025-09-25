# import numpy as np
# arr1 = np.array([1,2,3,4,5])
# print(arr1)
# arr2 = np.array([[1,2,3],[4,5,6]])
# print(arr2)

# import array
# a = array.array('i',[1,2,3])
# b = array.array('i',[4,5,6])
# result = array.array('i',[a[i]+b[i]for i in range (len(a))])
# print(result)

# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# result = a+b
# print(result)

# import numpy as np
# a = np.array([1,2,3])
# b = np.array([4,5,6])
# result = a+b
# print(result)

# import numpy as np
# arr = np.array ([1,2,3,4,5])
# print(arr.ndim)
# print(arr.shape)
# print(arr.size)
# print(arr.dtype)

# import numpy as np
# print(np.zeros(5))
# print(np.ones(5))
# print(np.arange(1,10,2))

# arr = np.array([10,20,30,40,50])
# print(arr[0])
# print(arr[-1])


# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)

# a = int(input("Enter a number: "))
# b = int(input("Enter a number: "))
# a+=b
# b=a-b
# a-=b
# print("after swaping: a=",a,"b =",b)



# a = int(input("Enter num1 "))
# b = int(input("Enter num2 "))
# if a==b:
#     print("both are equal")
# else:
#     print("both are not equal")

arr = [1,2,3,4,5]
arr.reverse()
print("reversed array:",arr)

arr = [10,20,30,40,50]
total = sum(arr)
average = total / len(arr)
print("sum:",average)
print("average:",average)

import numpy as np
arr = np.array([1,2,3,4,5,6])
reshaped = arr.reshape(2,3)
print("original array:",arr)
print("reshaped array:",reshaped)

import numpy as np
A = np.array([[1,2],
             [3,4]])
B = np.array([[5,6],
             [7,8]])
result = np.dot(A,B)
print("Multiplication result:\n", result)
