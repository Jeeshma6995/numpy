import numpy as np
import time
import matplotlib.pyplot as p
def next(grid,row,col):
     result=np.zeros((row, col), dtype=int)
     life=0
     death=0
     for i in range(0,row):
          for j in range(0,col):
            if(i>0 and grid[i-1,j]==1): 
                life+=1
            if(i<row-1 and grid[i+1,j]==1):
                life+=1
            if(j>0 and grid[i,j-1]==1):
                life+=1
            if(j<col-1 and grid[i,j+1]==1):
                life+=1

            if(i-1>0 and j-1>0 and grid[i-1,j-1]==1): 
                life+=1
            if(i<row-1 and j<col-1 and grid[i+1,j+1]==1):
                life+=1
            if(j-1>0 and i<row-1 and grid[i+1,j-1]==1):
                life+=1
            if(j<col-1 and i-1>0 and grid[i-1,j+1]==1):
                life+=1

            if(grid[i,j]==1 and life<2):
                result[i,j]=0
            elif((life==2 or life==3) and grid[i,j]==1):
                result[i,j]=1
            elif(life>3 and grid[i,j]==1):
                result[i,j]=0
            elif(grid[i,j]==0 and life==3):
                result[i,j]=1
            life=0
            death=0
     return result

grid = np.array([
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0]
])
img=p.imshow(grid,cmap="binary",vmin=0,vmax=1)
while(True):
   grid=next(grid,7,7)
   img.set_data(grid) 
   p.pause(0.5)