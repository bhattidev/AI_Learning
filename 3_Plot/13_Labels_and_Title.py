import matplotlib.pyplot as plt

x = [80, 85, 90, 95, 100, 105, 110, 115, 120, 125]
y = [240, 250, 260, 270, 280, 290, 300, 310, 320, 330]

plt.plot(x,y)

# Add labels to the x- and y-axis:
plt.xlabel("Average Pulse")
plt.ylabel("Calorie Burnage")



# Create a Title for a Plot

# Add a plot title and labels for the x- and y-axis:
# plt.title("Sports Watch Data")

# Set Font Properties for Title and Labels

# Set font properties for the title and labels:
font1 = {'family':'serif','color':'blue','size':20}
font2 = {'family':'serif','color':'darkred','size':15}

# plt.title("Sports Watch Data", fontdict = font1)
plt.xlabel("Average Pulse", fontdict = font2)
plt.ylabel("Calorie Burnage", fontdict = font2)


# Position the Title

# Position the title to the left:
plt.title('Sports Watch Datra', loc='left' )


plt.show()