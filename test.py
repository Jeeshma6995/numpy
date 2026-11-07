import numpy as np
array=np.array([[1,2,3],
                [9,2,3],
                [34,0,0]])
print(array[-1::])#row selection
print(array[::2])
print(array[:,-1:])