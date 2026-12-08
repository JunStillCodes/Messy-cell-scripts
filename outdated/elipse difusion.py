import numpy as np
import matplotlib.pyplot as plt

x_space=100
y_space=100

vertical=100
horizontal=100
dt=0.015
a=0.12
dx=x_space/(horizontal-1)
dy=y_space/(vertical-1)


def elipse(u,v,a,b):  
    c=np.zeros([x_space,y_space])
    for x in range(x_space): 
        for y in range(y_space): 
            if ((x-v)/a)**2+((y-v)/b)**2<1:
                c[x,y]=1
    return c


c=elipse(50,50,30,7)

i_sum_c=np.sum(c)




D=dx

def difuse_step(c):
    laplacian=((
        np.roll(c,-1, axis=1)+
               np.roll(c, 1, axis=1)-
               2*c
               )/dx**2+
                (np.roll(c,-1,axis=0)+
                np.roll(c,1, axis=0)-
                2*c)/dy**2
               )   
    reaction=c*(1-c)*(c-1/2)
    
    target_volume=a*c*(1-c)*(np.sum(c)-i_sum_c)
    
    difused=c+dt*D*laplacian+reaction*dt-dt*target_volume
    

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

def plotterinf(c, step):
    while True:
        c=difuse(c, step)
        plt.imshow(c, cmap="viridis")
        plt.show()
        print(np.sum(c))
    return c

plotterinf(c, 50)