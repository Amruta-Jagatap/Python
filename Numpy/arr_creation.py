# creating arrays from python lists
#np.array([ele11, ele2, ele3]) //converting list to array

import numpy as np 
arr = np.array([1, 2, 3, 4])
print(arr)

# creating arrays with  default values np.zeros(shape) (3) 1d, (3, 3) 2d
import numpy as np 
zeros_arr = np.zeros(3)
print(zeros_arr) #o/p - [0. 0. 0.]

# start arrays from one
import numpy as np 
ones_arr = np.ones((2, 3))
print(ones_arr)

#full(shape, value)
filled_Array = np.full((2, 2), 7)
print(filled_Array)

# creating sequences of numbers in numpy
#arrange()
#arrange(start, stop, step)
arr_seq = np.arange(1, 10, 2)
print(arr_seq)

#Creating Identity matrices eye(size)
Identity_matrix = np.eye(3)
print(Identity_matrix) 
# o/p - [[1. 0. 0.]
#        [0. 1. 0.]
#        [0. 0. 1.]]
