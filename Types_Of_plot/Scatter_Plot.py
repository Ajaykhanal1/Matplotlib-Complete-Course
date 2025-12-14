import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
 
x = np.linspace(1,11,10)
y =x**2  
plt.scatter(x,y, color ="red")
plt.title("Scatter Plot Example")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()