# Import pandas library (used for data manipulation, not used in this code but commonly imported)
import pandas as pd       

# Import numpy library (used for numerical operations, arrays, and math functions)
import numpy as np        

# Import matplotlib.pyplot library for plotting graphs
import matplotlib.pyplot as plt  

# Create 20 evenly spaced values between 0 and 10 (x-axis values)
x = np.linspace(0, 10, 20)  

# Calculate y values by squaring each x value (y = x^2)
y = x**2                     

# Create a figure object with a specific size (8x6 inches) and resolution (100 dots per inch)
fig = plt.figure(figsize=(8, 6), dpi=100)  

# Add the first axes (main plot) to the figure
# The list [left, bottom, width, height] specifies position and size of axes in figure coordinates (0-1)
axis1 = fig.add_axes([0.1, 0.1, 0.9, 0.9])   

# Add a second, smaller axes inside the figure (like an inset or zoomed plot)
axis2 = fig.add_axes([0.25, 0.55, 0.4, 0.4])  

# Plot x vs y on the first axes with circle markers
axis1.plot(x, y, marker='o')  

# Plot x vs y on the second axes with red color and 'x' markers
axis2.plot(x, y, color='red', marker='x')  

# Display the figure with both plots
plt.show()  
