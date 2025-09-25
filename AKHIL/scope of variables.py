# x = 100
# def func():
#     y = 50
#     print("inside function, x=",x)
#     print("inside function, y=",y)
# func()
# print("outside function, x=",x)
# print(y)

# def mul (a,b):
#     print("mul is :",a*b)
# mul(5,10)

# user = int(input("enter a number"))
# if user % 2 == 0:
#      print("even")
# else:
#     print("odd")
    
# n1 = int(input("enter first number"))
# n2 = int(input("enter second number"))

# def mul_numbers (a,b):
#     return a * b
# result = mul_numbers(n1,n2)
# print(result)

# n = int(input("enter a number"))

# def is_even(num):
#     if num % 2 == 0:
#         print("even")
#     else:
#         print("odd")
# is_even(n)

# n1 = int(input("enter number"))

# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
# print(factorial(n1))


# n1 = int(input("enter first number"))
# n2 = int(input("enter second number"))
# n3 = int(input("enter third number"))

# def largest_of_three(a,b,c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
# print(largest_of_three(n1, n2, n3)) 


# str = input("enter string")

# def reverse_string(s):
#     return s[::-1]
# print(reverse_string(str))

# def count_vowels(word):
#     vowels = "aeiouAEIOU"
#     count = 0
#     for char in word:
#         if char in vowels:
#             count += 1
#     return count
# print(count_vowels("programming")) 

# def square(x):
#     return x*x 
# numbers = [1,2,3,4,5]
# squared = list(map(square,numbers))
# print(squared)

# def is_even(x):
#     return x % 2 == 0
# numbers = [1,2,3,4,5,6]
# even_numbers = list(filter(is_even,numbers))
# print(even_numbers)

# from functools import reduce
# def add (x,y):
#     return x+y
# numbers = [1,2,3,4,5]
# sum_numbers = reduce(add,numbers)
# print(sum_numbers)

