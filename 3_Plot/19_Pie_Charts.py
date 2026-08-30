import matplotlib.pyplot as plt
import numpy as np
# y = np.array([35, 25, 25, 15])
# plt.pie(y)
# plt.show() 


# Labels
y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

# plt.pie(y, labels = mylabels)
# plt.show() 


# Start Angle
# Start the first wedge at 90 degrees:
# plt.pie(y, labels = mylabels, startangle = 90)
# plt.show() 


# Explode
# Pull the "Apples" wedge 0.2 from the center of the pie:
myexplode = [0.2, 0, 0, 0]
# plt.pie(y, labels = mylabels, explode = myexplode)
# plt.show() 

# Shadow
# plt.pie(y, labels = mylabels, explode = myexplode, shadow = True)


# Colors
# Specify a new color for each wedge:
mycolors = ["black", "hotpink", "b", "#4CAF50"]
# plt.pie(y, labels = mylabels, colors = mycolors)
# plt.show() 


# Legend
# plt.pie(y, labels = mylabels)
# plt.legend()
# plt.show() 

# Legend With Header
# Add a legend with a header:
plt.pie(y, labels = mylabels)
plt.legend(title = "Four Fruits:")
plt.show() 




# 'r' - Red
# 'g' - Green
# 'b' - Blue
# 'c' - Cyan
# 'm' - Magenta
# 'y' - Yellow
# 'k' - Black
# 'w' - White