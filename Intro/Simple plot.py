# Import pandas library (commonly used for data handling, not used in this code)
import pandas as pd

# Import numpy library for numerical operations and array handling
import numpy as np

# Import matplotlib.pyplot for plotting graphs
import matplotlib.pyplot as plt

# Create 20 evenly spaced numbers between 0 and 10 for the x-axis
x = np.linspace(0, 10, 20)

# Calculate y values as the square of x (y = x^2)
y = x ** 2

# Plot x vs y as a line plot with circle markers at each point
plt.plot(x, y, marker='o')

# Add a title to the plot
plt.title('Plot of y = x^2')

# Label the x-axis
plt.xlabel('x values')

# Label the y-axis
plt.ylabel('y values')

# Display the plot
plt.show()
