# f = open("data.txt","r")
# print(f.read(1))
# print(f.read(5))
# f.close()

# f = open("data.txt","r")
# print(f.readline())
# print(f.readline())
# f.close()

# f = open ("data.txt","r")
# lines = f.readlines()
# print(lines)
# f.close()

# Q1

# with open('students.txt', 'w') as file:
#     for i in range(5):
#         name = input(f"Enter the name of student {i+1}: ")
#         file.write(name + '\n')

# print("Student names have been written to students.txt")

# Q2

# import os

# filename = 'students.txt'

# if os.path.exists(filename):
#     with open(filename, 'r') as file:
#         content = file.read()
#         print(f"Contents of {filename}:\n{content}")
# else:
#     print(f"The file '{filename}' does not exist.")

# Q3

# name = "Akhil"

# with open('student.txt', 'w') as file:
#     file.write(name)

# print("Akhil has been written to student.txt")

# Q4

# def sum_of_elements(lst):
#     return sum(lst)

# numbers = [1, 2, 3, 4, 5]
# print(sum_of_elements(numbers))  

# Q5

# def sum_and_average(arr):
#     total = sum(arr)
#     average = total / len(arr) if arr else 0  
#     return total, average

# numbers = [10, 20, 30, 40, 50]
# total, avg = sum_and_average(numbers)

# print(f"Sum: {total}")
# print(f"Average: {avg}")

# Q6

# marks = int(input("Enter the student's marks (0-100): "))

# if marks >= 75:
#     print("Grade: Distinction - Passed")
# elif marks >= 50:
#     print("Grade: Pass")
# elif marks >= 0:
#     print("Grade: Fail")
# else:
#     print("Invalid marks entered")

# Q7

# my_list = [10, 20, 30, 40, 50]

# element = int(input("Enter the element to check: "))

# if element in my_list:
#     print(f"{element} is present in the list.")
# else:
#     print(f"{element} is not present in the list.")

# if element not in my_list:
#     print(f"{element} is definitely not in the list.")
# else:
#     print(f"{element} was found in the list.")

