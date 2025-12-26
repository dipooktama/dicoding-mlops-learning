import matplotlib
import matplotlib.pyplot as plt

matplotlib.use('TkAgg')

# data
x = [1,2,3,4,5]
y = [2,4,6,8,10]

# make line plot
plt.plot(x,y)

# add title and axis label
plt.title("contoh plot garis")
plt.xlabel("x")
plt.ylabel("y")

plt.show()