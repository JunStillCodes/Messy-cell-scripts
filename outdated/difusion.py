
import matplotlib.pyplot as plt
import random as rd  

c=[rd.uniform(0,100) for i in range(20)]

total_x=100 

dx=100/(len(c)-1)
dt=0.1 
D=10

def difuse_step(array): 
    array_new=[]
    
    for x in range(0, len(array)):
        if x!=0 and x!=len(array)-1: 
            c_new=array[x] + D*dt/(dx**2)*(array[x+1]-2*array[x]+array[x-1])
            array_new.append(c_new)
        else: 
            array_new.append(0)
            
    array_new[0]=array_new[1]
    
    array_new[-1]=array_new[-2]
    
    return array_new
        
def difuse(array, step): 
    for i in range(step):  
        array=difuse_step(array)
    return array 



def  ploter(array, step, iterations):
    x=[i for i in range(len(c))]
    for i in range(iterations+1):
        array=difuse(array, step)
        plt.scatter(x, array)
        plt.show()
    return array

print(ploter(c, 100, 100))
