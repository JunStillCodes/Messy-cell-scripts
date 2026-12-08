import numpy as np
import matplotlib.pyplot as plt

x_space=100
y_space=100

vertical=100
horizontal=100
dt=0.01
volume_par=0.5
rep_par=1
attrac_par=1
dx=x_space/(horizontal-1)
dy=y_space/(vertical-1)

def elipse(u,v,a,b):  
    c=np.zeros([x_space,y_space])
    for x in range(x_space): 
        for y in range(y_space): 
            if ((x-v)/a)**2+((y-u)/b)**2<1:
                c[x,y]=1
    return c



cells=[]
for i in range(4):
    u=np.random.randint(100)
    v=np.random.randint(100)
    a=np.random.randint(1,10)
    b=np.random.randint(1,10)
    cell=elipse(u,v,a,b)
    cells.append(cell)

i_cell_volume=[] #each cells initial volume

for cell in cells:
    volume=np.sum(cell)
    i_cell_volume.append(volume) 
    




D=dx

def difuse_step(cells, cell_index, target_volume):
    
    def h(c):
        h=c**2*(3-2*c)
        return h
    
    c=cells[cell_index]
    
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
    
    repulsion=np.zeros(c.shape)
    
    for other_cell_index in range(len(cells)):
        if other_cell_index==cell_index:
            continue 
        else: 
            repulsion+=-rep_par*c*(1-c)*h(cells[other_cell_index])
            
            
    attraction=np.zeros(c.shape) 
        
    for other_cell_index in range(len(cells)):
        if other_cell_index==cell_index:
            continue 
        else: 
             attraction+=attrac_par*c*(1-c)*laplacian(h(cells[other_cell_index]))
             
    
    
    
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


def plotter(cells, i_cell_volume, step):
    while True:
        cells=difuse_iter_all(cells,i_cell_volume,step)
        matrix=sum(cells)
        
        plt.imshow(matrix, cmap="viridis")
        plt.show()
        plt.xlabel("x")
        plt.ylabel("y")
        
    
plotter(cells, i_cell_volume, 100)
    
        
        
