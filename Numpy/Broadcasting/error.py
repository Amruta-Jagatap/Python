import numpy as np

arr1 = np.array([[1, 2, 3],[4, 5, 6]]) # size (2, 3)
arr2 = np.array([[1, 2]]) # size (2)

result = arr1 + arr2 # different size brodcasting error

print(result)