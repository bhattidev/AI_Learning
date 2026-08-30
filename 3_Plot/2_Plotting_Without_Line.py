# Draw two points in the diagram, one at position (1, 3) and one in position (8, 10):
import matplotlib.pyplot as plt

xpoints = [1, 8]
ypoints = [3, 10]

plt.plot(xpoints, ypoints, 'o')
plt.show()