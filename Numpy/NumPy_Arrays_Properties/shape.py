#arrys shape & size - how many rows and columns
import numpy as np

arr_2d = np.array([[1, 2, 3 ],
                   [4, 5, 6 ]])

print(arr_2d.shape) #o/p- (2, 3)

# Size - total numbers of elements in an array
print(arr_2d.size) #o/p- 6

# ndin -no of eliminations array.ndim
print(arr_2d.ndim) #o/p- 2

# dtype - ddatatype of elements under aarray - array.dtype
print(arr_2d.dtype) #o/p- int64