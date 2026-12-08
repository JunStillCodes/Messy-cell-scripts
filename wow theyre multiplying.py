import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import LinearSegmentedColormap

x_space=200
y_space=200

vertical=200
horizontal=200


dx=x_space/(horizontal-1)
dy=y_space/(vertical-1)


dt=0.01
volume_par=0.01
rep_par=2
attrac_par=1
division_par=1.7
coe_target_volume=1
D=dx


def elipse(u,v,a,b):  
    c=np.zeros([vertical,horizontal])
    for x in range(horizontal): 
        for y in range(vertical): 
            if ((x-v)/a)**2+((y-u)/b)**2<1:
                c[x,y]=1
    return c


cells = [

    elipse(100, 115, 5, 10),
    elipse(110, 105, 5, 10),
    elipse(100, 105, 5, 10),


]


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
   
    target_mul=1+0.5*np.sum(c)/target_volume
    
    volume=volume_par*c*(1-c)*(np.sum(c)-target_mul*coe_target_volume*target_volume)
    
    
    repulsion=-rep_par*c*(1-c)*(other_cells)
    
    attraction=attrac_par*c*(1-c)*laplacian((other_cells))
    
    
    
    
    new_c=c+dt*D*laplacian(c)+reaction*dt-dt*volume+repulsion*dt+attraction*dt
    
    
    

    return new_c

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
    return (x_center,y_center)



def line_decider(cell):
    center=center_mass(cell)
    angle=np.random.uniform(0,2*np.pi)
    return (center, angle)

def difuse_step_all(cells, i_cell_volume): 
    new_cells=[]
    

        
    for cell_index in range(len(cells)): 
        
        c=difuse_step(cells, cell_index , i_cell_volume[cell_index])
        
        new_cells.append(c)
        
    for cell_index in range(len(new_cells)): #check for cells with more than 1.7x their initial volume
        new_cell=new_cells[cell_index]
        cell_volume=np.sum(new_cells[cell_index])
        
        if cell_volume>division_par*i_cell_volume[cell_index]:
            
            half_cell=np.zeros(new_cell.shape)
            
            line=line_decider(new_cell)
            
            for x in range(horizontal):
                for y in range(vertical): 
                    if y<line[0][1]-np.tan(line[1])*(line[0][0]-x):
                        half_cell[y,x]=new_cell[y,x]
                        
            upper_half_cell=new_cell-half_cell 
            
            new_cells[cell_index]=half_cell
            i_cell_volume[cell_index]=np.sum(half_cell)
            new_cells.append(upper_half_cell)
            i_cell_volume.append(np.sum(upper_half_cell))
            print(f"num of cells {len(cells)}")  
            
            
            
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
        "red",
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
        
