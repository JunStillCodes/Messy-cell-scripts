import numpy as np
import matplotlib.pyplot as plt

x_space=2000
y_space=2000

vertical=100
horizontal=100
dt=1
c=np.random.rand(vertical, horizontal)
D=1

dx=x_space/(horizontal-1)
dy=y_space/(vertical-1)

def difuse_step(c):
    laplacian=((c[1:-1,2:]+                #rectangle but to the right
               c[1:-1,0:-2]-              #rectangle in the left
               2*c[1:-1,1:-1])/(dx**2)+        #the one in the center
               (c[0:-2,1:-1]+             #rectangle on the top
               c[2:, 1:-1]-               #u will never guess what this is
               2*c[1:-1,1:-1])/(dy**2)          #rectangle to the center
               )                  
    
    laplacian_big = np.zeros((vertical, horizontal))
    laplacian_big[1:-1,1:-1]=laplacian
    difused=c+laplacian_big*dt*D
    
    difused[1:-1,0]=difused[1:-1,1]     #left columm without the corners 
    difused[1:-1,-1]=difused[1:-1,-2]   #right columm without the corners 
    difused[0,0:]=difused[1,0:]         #top row (includes the corner)
    difused[-1,0:]=difused[-2,0:]       #bottom row (includes ther corner)
    return difused

def difuse(c, iterations):
    for i in range(iterations):
        c=difuse_step(c)
    return c

def plotter(c, step, iterations):
    for i in range(iterations):
        c=difuse(c, step)
        plt.imshow(c, cmap="viridis")
        plt.show()
        print(np.sum(c))
    return c

plotter(c, 50, 1000)

    
              
           
           
    
