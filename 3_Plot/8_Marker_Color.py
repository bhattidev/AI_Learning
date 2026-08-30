
import matplotlib.pyplot as plt

ypoints = [3, 8, 1, 10]

# Set the EDGE color to red:
plt.plot(ypoints, marker='o', ms=20, mec='r')

# Set the FACE color to red:
plt.plot(ypoints, marker='o', ms=20, mfc='r')

# Set the color of both the edge and the face to red:
plt.plot(ypoints, marker = 'o', ms = 20, mec = 'r', mfc = 'r')

# Mark each point with a beautiful green color:
plt.plot(ypoints, marker = 'o', ms = 20, mec = '#4CAF50', mfc = '#4CAF50')

# Mark each point with the color named "hotpink":
plt.plot(ypoints, marker = 'o', ms = 20, mec = 'hotpink', mfc = 'hotpink')    
    
    
plt.show()