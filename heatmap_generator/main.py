import numpy as np
import matplotlib.pyplot as p
def min():
    val=np.min(arr)
    print(f"MIN:{val}")
def max():
    val=np.max(arr)
    print(f"MAX:{val}")
def visulize():
    #imshow used to convert numbers into colours and colourmaps has all cmap colours that we can use
    p.imshow(arr,cmap="viridis")
    print(p.colormaps())
    p.show()
def threshold():
    val=(np.greater(arr,30))
    print(val)
def avg_row():
    #axis in these situations where we use loop to go through each row/col.row->axis=1..col->axis=0
    val=(np.average(arr,axis=1))
    print(val)
def avg_col():
    val=[]
        #slicing doesnt return normal valuse it returns in uint etc .. 
        #so,to covert them into normal values we use item()
    val=(np.average(arr,axis=0))
    print(val)
arr=[
    [34,34,45,56,23],
    [34,324,-87,5,13],
    [12,34,-90,-23,1]
]
arr=np.array(arr)
min()
max()
visulize()
threshold()
avg_row()
avg_col()