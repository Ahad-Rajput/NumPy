import numpy as np

# 3D Array
arr = np.array([[[1,2,3,4]], [[5,6,7,8]],[[9,0,1,2]]])
# print(arr)
# print(f"Shape of array: {arr.shape}")
# print(f"Dimensions of array: {arr.ndim}")
# print(f"Size of array: {arr.size}")


# Reshape 

arr1 = np.array([[[2,4,6,8]], [[3,5,7,9]],[[0,1,9,10]]])
# print(arr1)
# print(arr1.shape)
# print(arr1.ndim)

# arr2 = arr1.reshape(6,2)
arr2 = arr1.reshape(2,6)   # Changing 3D to 2D
# print(arr2)
# print(arr2.shape)
# print(arr2.ndim)

ar = np.array([1,2,4,5,8])
# print(ar)
# print(ar.shape)
# print(ar.ndim)

br = ar.reshape(-1,1)  # Changing 3D to 2D
# print(br)
# print(br.shape)# print(br.ndim)

"""
Here, You have 5 elements total, so:

rows * columns = 5

Since columns = 1:

rows * 1 = 5 => rows = 5

Therefore your input (1D) :  [1, 2, 4, 5, 8]

convert to this output (2D): 
[
 [1],
 [2],
 [4],
 [5],
 [8],
]

"""
cr = ar[np.newaxis, :]
# cr = ar.reshape(1,-1)
# print(cr)
# print(cr.ndim)

"""
Here, rows * columns = 5

Since rows = 1:

1 * columns = 5 => columns = 5

Therefore your input (1D) :  [1, 2, 4, 5, 8]

convert to this output (2D): 
[[1, 2, 4, 5, 8]]

"""

# Performing some operations on array 

# Slicing of 2D
l1 = np.array([[1,2,3,4], [0,9,8,7], [5,1,0,6]])
# print(l1[0:, 0:])  # [row, column]

# print(l1[l1 > 5])  # Provide the array of elements that are greater than 5

print(l1[l1 % 2 == 0]) # Provide the array of even numbers 
print(l1[l1 % 2 == 1]) # Provide the array of odd numbers 