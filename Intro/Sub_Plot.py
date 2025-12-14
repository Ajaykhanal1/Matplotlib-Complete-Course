# Import numpy for numerical operations
import numpy as np

# Import matplotlib.pyplot for plotting graphs
import matplotlib.pyplot as plt

# Import pandas (not used in this code, but commonly imported for data handling)
import pandas as pd

# Create 20 evenly spaced numbers from 0 to 10 (x-axis)
x = np.linspace(0, 10, 20)

# Calculate y values as the square of x
y = x ** 2

# Create a subplot layout with 2 rows and 2 columns, and activate the first subplot
plt.subplot(2, 2, 1)  
# NOTE: You didn't plot anything here yet; this is just reserving space for the first subplot

# Activate the fourth subplot in the 2x2 grid
plt.subplot(2, 2, 4)  

# Plot x vs y on the fourth subplot with circle markers
plt.plot(x, y, marker='o')

# Add title to the subplot
plt.title('Plot of y = x^2')

# Label x-axis
plt.xlabel("X-axis")

# Label y-axis
plt.ylabel("Y-axis")

# Display all subplots
plt.show()
