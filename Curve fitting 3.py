import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("data3.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]
plt.scatter(xdata,ydata)
plt.show()
def f(x, a, b, c):
    return a*np.exp((b*x)+c)
fit = curve_fit(f, xdata, ydata)
print(fit[0])
a = fit[0][0]
b = fit[0][1]
c = fit[0][2]
print(f"{a} exp({b}x+c)")
plt.scatter(xdata,ydata)
plt.plot(xdata, f(xdata, a, b, c))
plt.show()
