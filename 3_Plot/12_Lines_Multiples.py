import matplotlib.pyplot as plt

y1 = [3, 8, 1, 10]
y2 = [6, 2, 7, 11]

# Draw two lines by specifying a plt.plot() function for each line:
plt.plot(y1)
plt.plot(y2)



# Draw two lines by specifiyng the x- and y-point values for both lines:
x1 = [0, 1, 2, 3]
y1 = [3, 8, 1, 10]
x2 = [0, 1, 2, 3]
y2 = [6, 2, 7, 11]

plt.plot(x1,y1,x2,y2)


plt.show()