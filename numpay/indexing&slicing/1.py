import numpy as np

numbers = np.array([10, 20, 30, 40, 50])

# print(numbers[0])
# print(numbers[1])
# print(numbers[3])

# print(numbers[-1])
# print(numbers[-2])

# Slicing 

numbers = np.array([10, 20, 30, 40, 50])

# print(numbers[1:4])
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[::2])
# print(numbers[::-1])

# 2D Indexing 

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[0, 1])
print(arr[1, 2])
print(arr[2, 0])

# 2D Slicing
print(arr[0:2, 0:2]) # isme phely 1st column select hua phir 2nd
