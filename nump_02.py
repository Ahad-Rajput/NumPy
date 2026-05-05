import numpy as np

# arr = np.arange(0,11,2)
arr = np.arange(0, 23, 1.5)  # 1.5 is the differernce between numbers
# print(arr)


a = np.linspace(0, 10, num=5)
# a = np.linspace(0, 20, num=10)
# print(a)
# print(a.dtype)  # Gives the data type of the array


a = np.linspace(0, 20, num=10, dtype=np.int64)  # Can print elements according to the data type
# print(a)

# b = np.ones(2, dtype=np.int64)
b = np.ones(2, dtype=np.float64)
# print(b)

# Concatenate of 1D & 2D arrays

arr1 = np.array([0,9,8,7,6])
arr2 = np.array([1,2,3,4])

# result = np.concatenate((arr1, arr2))

arr3 = np.array([[5,6], [2,3]])
arr4 = np.array([[1,2]])

result = np.concatenate((arr3, arr4))

# print(result)
# print(result.shape)

x = np.array([[4,1], [5,6]])
y = np.array([[9,0],[1,7]])

# z = np.concatenate((x, y), axis=0) # Concatenate along x-axis
z = np.concatenate((x, y), axis=1) # Concatenate along y-axis
print(z)

# Sorting of 1D array
sort = np.sort(arr1)
# print(sort)