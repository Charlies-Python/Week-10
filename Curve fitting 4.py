import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
data = np.genfromtxt("data4.csv", delimiter=",")
xdata = data[:,0]
ydata = data[:,1]
plt.scatter(xdata,ydata)
plt.show()
def f(x, a, b, c, d):
    return a * np.sin((b * x)+c)+d
fit = curve_fit(f, xdata, ydata)
print(fit[0])
a = fit [0][0]
b = fit [0][1]
c = fit [0][2]
d = fit [0][3]
print(f"a*sin({b*x}+c)+d")
plt.scatter(xdata,ydata)
plt.plot(xdata, f(xdata, a, b, c, d))
plt.show()
