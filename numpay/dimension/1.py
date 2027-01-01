import numpy as np

# 1D array ka example hai.
arr = np.array([10, 20, 30, 40, 50])

print(arr)
print(arr.ndim)
print(arr.shape)

# 2D array ka example hai.


arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr)
print(arr.ndim)
print(arr.shape)

# 3D array ka example hai.
# 3D mein multiple 2D arrays hoti hain.

arr = np.array([
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
])

print(arr)
print(arr.ndim)
print(arr.shape)
