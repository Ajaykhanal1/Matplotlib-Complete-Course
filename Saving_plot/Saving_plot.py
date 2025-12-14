import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
 
x = np.linspace(1,11,10)
y =x**2  
plt.plot(x,y)
plt.title("Simple Plot")
plt.xlabel("X-axis")
plt.ylabel("Y-axis")
plt.show()
plt.savefig("Simple_Plot.png")