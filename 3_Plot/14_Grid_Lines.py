import matplotlib.pyplot as plt

x = [80, 85, 90, 95, 100, 105, 110, 115, 120, 125]
y = [240, 250, 260, 270, 280, 290, 300, 310, 320, 330]

plt.plot(x,y)

plt.title("Sports Watch Data")
plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")

# Add grid lines to the plot:
# plt.grid()


# Display only grid lines for the x-axis:
# plt.grid(axis='x')

# Display only grid lines for the y-axis:
# plt.grid(axis='y')

# Set Line Properties for the Grid

# Set the line properties of the grid:
# plt.grid(color='green', linestyle='--', linewidth=0.5)


plt.show()