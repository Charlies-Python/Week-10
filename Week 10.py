import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from sympy.abc import x, y
data = np.genfromtxt("curve-data.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]
plt.scatter(xdata,ydata)
def f(x, a, b, c, d):
    return a*x**3+b*x**2+c*x+d
plt.xlabel("x-axis")
plt.ylabel("Y-axis")
plt.title("Graph to show a*x**3 + b*x + c*x + d")
plt.show()
