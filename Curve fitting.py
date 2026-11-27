import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("data.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]
plt.scatter(xdata,ydata)
plt.show()
def f(x, a, b):
    return a*np.exp(b*x)
fit = curve_fit(f, xdata, ydata)
print(fit[0])
a = fit[0][1]
b = fit [0][1]
print(f"{a} exp({b}x)")
plt.scatter(xdata,ydata)
plt.plot(xdata, f(xdata, a, b))
plt.show()
