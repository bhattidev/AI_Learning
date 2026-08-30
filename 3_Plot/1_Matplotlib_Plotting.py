import matplotlib.pyplot as plt

xpoints = [1, 2, 3, 4, 5]
ypoints = [2, 4, 6, 8, 10]

plt.plot(xpoints, ypoints)

plt.show()

# Plotting x and y points
# Draw a line in a diagram from position (1, 3) to position (8, 10):

import matplotlib.pyplot as plt
import numpy as np

xpoints = np.array([1, 8])
ypoints = np.array([3, 10])

plt.plot(xpoints, ypoints)
plt.show()