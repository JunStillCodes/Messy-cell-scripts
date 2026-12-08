#center of mass 
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

x_space=100
y_space=100

vertical=100
horizontal=100


dx=x_space/(horizontal-1)
dy=y_space/(vertical-1)


dt=0.01
volume_par=0.5
rep_par=1
attrac_par=1
D=dx

def elipse(u,v,a,b):  
    c=np.zeros([vertical,horizontal])
    for x in range(horizontal): 
        for y in range(vertical): 
            if ((x-v)/a)**2+((y-u)/b)**2<1:
                c[x,y]=1
    return c


cells = [
    elipse(50, 75, 5, 10),
    ]

cmap = LinearSegmentedColormap.from_list(
    "blue_red",
    [
        "midnightblue",
        "royalblue",
        "cyan",
        "purple",
        "orangered",
        "darkred"
        ]
    )
plt.imshow(cells[0], cmap=cmap)
plt.show()

def center_mass(cell):
    total_c=np.sum(cell)
    x_momentum=0
    y_momentum=0
    for x in range(horizontal):
        x_momentum+=x*np.sum(cell[:,x])
    for y in range(vertical):
        y_momentum+=y*np.sum(cell[y,:])
    x_center=x_momentum/total_c
    y_center=y_momentum/total_c
    return (int(x_center), int(y_center))

print(center_mass(cells[0]))

def line_decider(cell):
    center=center_mass(cell)
    angle=np.random.uniform(0,2*np.pi)
    slope=np.tan(angle)
    return (center, slope)


    
        