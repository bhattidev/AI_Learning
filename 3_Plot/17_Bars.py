# Matplotlib Bars
import matplotlib.pyplot as plt
import numpy as np

# x = np.array(["A", "B", "C", "D"])
# y = np.array([3, 8, 1, 10])
# plt.bar(x,y)

# x = ["APPLES", "BANANAS"]
# y = [400, 350]
# plt.bar(x, y)


# Horizontal Bars
x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])
# plt.barh(x, y)

# Bar Color
# plt.bar(x, y, color = "red")

# Color Names
# plt.bar(x, y, color = "hotpink")

# Color Hex
# plt.bar(x, y, color = "#4CAF50")

# Bar Width
# plt.bar(x, y, width = 0.1)

# Bar Height
plt.barh(x, y, height = 0.1)

plt.show()