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
print(b)