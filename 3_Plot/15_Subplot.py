import matplotlib.pyplot as plt
# Draw 2 plots:
#plot 1:
x = [0, 1, 2, 3]
y = [3, 8, 1, 10]

# plt.subplot(1, 2, 1)
# plt.plot(x,y)

# #plot 2:
x = [0, 1, 2, 3]
y = [10, 20, 30, 40]

# plt.subplot(1, 2, 2)
# plt.plot(x,y)

plt.show()


# Draw 2 plots on top of each other:
# plt.subplot(2, 1, 1)
# plt.plot(x,y)

# plt.subplot(2, 1, 2)
# plt.plot(x,y)


# # Draw 6 plots:
# x = [0, 1, 2, 3]
# y = [3, 8, 1, 10]

# plt.subplot(3, 2, 1)
# plt.plot(x,y)

# x = [0, 1, 2, 3]
# y = [10, 20, 30, 40]

# plt.subplot(3, 2, 2)
# plt.plot(x,y)

# x = [0, 1, 2, 3]
# y = [3, 8, 1, 10]

# plt.subplot(3, 2, 3)
# plt.plot(x,y)

# x = [0, 1, 2, 3]
# y = [10, 20, 30, 40]

# plt.subplot(3, 2, 4)
# plt.plot(x,y)

# x = [0, 1, 2, 3]
# y = [3, 8, 1, 10]

# plt.subplot(3, 2, 5)
# plt.plot(x,y)

# x = [0, 1, 2, 3]
# y = [10, 20, 30, 40]

# plt.subplot(3, 2, 6)
# plt.plot(x,y)


# # Title

# # plot 1:
# x = [0, 1, 2, 3]
# y = [3, 8, 1, 10]

# plt.subplot(1,2,1)
# plt.plot(x,y)
# plt.title('SALES')

# #plot 2:
# x = [0, 1, 2, 3]
# y = [10, 20, 30, 40]

# plt.subplot(1, 2, 2)
# plt.plot(x,y)
# plt.title("INCOME")
# plt.show()

# Super Title

# Add a title for the entire figure:
#plot 1:
x = [0, 1, 2, 3]
y = [3, 8, 1, 10]

plt.subplot(1, 2, 1)
plt.plot(x,y)
plt.title("SALES")

#plot 2:
x = [0, 1, 2, 3]
y = [10, 20, 30, 40]

plt.subplot(1, 2, 2)
plt.plot(x,y)
plt.title("INCOME")

plt.suptitle("MY SHOP")
plt.show()