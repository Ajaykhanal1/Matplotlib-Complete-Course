import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg

# Load an image from file
image = mpimg.imread('E:/Python Programming/Matplotlib/Working_with_Image/Nature.jpg')

# Display the image
plt.imshow(image)

# Remove axis ticks and labels
plt.axis('off')
plt.show()