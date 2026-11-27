import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("data2.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]
plt.scatter(xdata,ydata)
plt.show()
def f(x, a):
    return np.sin(a * x)
fit = curve_fit(f, xdata, ydata)
print(fit[0])
a = fit[0][0]
print(f"sin({a} x)")
plt.scatter(xdata,ydata)
plt.plot(xdata, f(xdata, a))
plt.show()
