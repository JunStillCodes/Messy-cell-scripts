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
    # Left tip
    elipse(50, 75, 5, 10),

    # Narrowing section
    elipse(45, 65, 5, 10),
    elipse(55, 65, 5, 10),

    # Lower-middle
    elipse(40, 55, 5, 10),
    elipse(50, 55, 5, 10),
    elipse(60, 55, 5, 10),

    # Upper-middle
    elipse(35, 45, 5, 10),
    elipse(55, 45, 5, 10),
    elipse(65, 45, 5, 10),

    # Right section
    elipse(40, 35, 5, 10),
    elipse(50, 35, 5, 10),
    elipse(60, 35, 5, 10),
]
  #condição inicial feito pelo chat!

i_cell_volume=[] #each cells initial volume

for cell in cells:
    volume=np.sum(cell)
    i_cell_volume.append(volume) 
    






def difuse_step(cells, cell_index, target_volume):
    
    def h(c):
        h=c**2*(3-2*c)
        return h
    c=cells[cell_index]
    
    all_cells_matrix=sum(h(cell) for cell in cells)
    other_cells=all_cells_matrix-h(c)
    
    
    
    def laplacian(c):
        laplacian=((
            np.roll(c,-1, axis=1)+
                   np.roll(c, 1, axis=1)-
                   2*c
                   )/dx**2+
                    (np.roll(c,-1,axis=0)+
                    np.roll(c,1, axis=0)-
                    2*c)/dy**2
                   )   
        return laplacian
    
    reaction=c*(1-c)*(c-1/2)
   
    
    volume=volume_par*c*(1-c)*(np.sum(c)-target_volume)
    
    
    repulsion=-rep_par*c*(1-c)*(other_cells)
    
    attraction=attrac_par*c*(1-c)*laplacian((other_cells))
             
    
    
    
    new_c=c+dt*D*laplacian(c)+reaction*dt-dt*volume+repulsion*dt+attraction*dt
    

    return new_c

def difuse_step_all(cells, i_cell_volume): 
    new_cells=[]
    

        
    for cell_index in range(len(cells)): 
        
        c=difuse_step(cells, cell_index , i_cell_volume[cell_index])
        
        new_cells.append(c)
    return new_cells

def difuse_iter_all(cells, i_cell_volume, iterations):
    
    for i in range(iterations):
        cells=difuse_step_all(cells, i_cell_volume)
        
    return cells





fig, ax=plt.subplots()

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

im=plt.imshow(sum(cells), cmap=cmap, vmin=0, vmax=1)





def update(frame, cells, i_cell_volume):
    
    cells[:]=difuse_iter_all(cells, i_cell_volume,10)
    
    im.set_array(sum(cells))
    
    return [im]
        
ani = FuncAnimation(
    fig,
    lambda frame: update(frame, cells, i_cell_volume),
    frames=None,
    interval=1,
    blit=True,
    cache_frame_data=False
)

plt.show()
        
