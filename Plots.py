#Original scatterplot
import matplotlib.pyplot as plt
height = [163, 162, 155, 161, 161, 172, 170, 157, 158, 167, 167, 160, 165, 160, 174, 163, 163, 161, 172.5, 179.1, 157, 186, 168, 187, 161, 188, 165, 186, 160, 186, 180, 168.5, 167, 175, 169, 173, 176, 180, 175]
journey = [5, 2, 3, 4, 4, 3, 60, 2, 2, 40, 3, 5, 3, 3, 2, 2, 30, 40, 30, 20, 5, 5, 5, 3, 3, 5, 5, 2, 2, 3, 5, 3, 2, 2, 3, 2, 2, 2, 2]
plt.scatter(journey,height)
plt.xlabel("Journey to university (mins)")
plt.ylabel("Height (cm)")
plt.title("Commute time vs. height")
plt.show()

#Eye colour graph
import matplotlib.pyplot as plt
height_br = [163, 162, 170, 157, 158, 167, 167, 160, 174, 163, 172.5, 179.1, 157, 186, 168, 187, 180]
height_bl = [155, 172, 160, 161, 161, 188, 165, 186, 160, 186, 180, 167, 175, 173, 176, 175]
height_gr = [161, 161, 165, 163, 168.5, 169]
exercise_br = [1, 2, 3, 2, 1, 0, 1, 2, 3.5, 1, 0.5, 4, 3, 6, 5, 4, 9]
exercise_bl = [2, 5, 2, 1, 0, 1, 1, 5, 2, 4, 4, 3, 4, 2, 5, 4]
exercise_gr = [2, 2, 0, 1, 0, 3]
plt.scatter(height_br,exercise_br,c="brown",marker="o",label="Brown")
plt.scatter(height_bl,exercise_bl,c="blue",marker="*",label="Blue")
plt.scatter(height_gr,exercise_gr,c="green",marker="d",label="Green/hazel")
plt.xlabel("Exercise per week (hours)")
plt.ylabel("Height (cm)")
plt.title("Exercise time vs height for different eye colours")
plt.legend()
plt.show()

#Many graphs together
import matplotlib.pyplot as plt
import numpy as np
height = [163, 162, 155, 161, 161, 172, 170, 157, 158, 167, 167, 160, 165, 160, 174, 163, 163, 161, 172.5, 179.1, 157, 186, 168, 187, 161, 188, 165, 186, 160, 186, 180, 168.5, 167, 175, 169, 173, 176, 180, 175]
plt.subplot(2,2,1)
plt.hist(height)
plt.xlabel("Height (cm)")
eyes = [16, 17, 5, 1]
eyes_labels = ('Blue', 'Brown', 'Green', 'Hazel')
plt.subplot(2,2,2)
plt.pie(eyes, labels=eyes_labels, autopct='%.1f%%')
plt.title("Eye colours")
alcohol_labels = [0, 2, 4, 5, 7, 8, 10, 12, 15, 20]
alcohol_data = [19, 2, 1, 3, 1, 2, 6, 2, 2, 1]
plt.subplot(2,2,3)
plt.bar(alcohol_labels,alcohol_data)
plt.xlabel("Units of alcohol per week")
x = np.arange(0,2*np.pi,0.01)
f = np.sin(3*x/2)
plt.subplot(2,2,4)
plt.plot(x,f)
plt.xlabel(r"$x$")
plt.ylabel(r"$f(x)$")
plt.title(r"Plot of $f(x)=\sin\left(\frac{3x}{2}\right)$")
plt.tight_layout()
plt.show()

#Exercise
import matplotlib.pyplot as plt
import numpy as np
time = [12, 12.25, 12.5, 12.75, 13, 13.25, 13.5, 13.75, 14, 14.25, 14.5, 14.75, 15, 15.25, 15.5, 15.75, 16, 16.25, 16.5, 16.75, 17, 17.25]
temperature = [17.0, 13.1, 0.0, 0.0, 0.2, 70.4, 43.1, 6.9, 28.8, 0.0, 1.0, 10.4, 19.6, 32.4, 12.6, 1.0, 25.5, 28.6, 18.4, 30.9, 12.4, 32.9]
plt.scatter(time, temperature)
plt.xlabel("Time")
plt.ylabel("Temperature (C)")
plt.title("Temperature of CPU over time")
plt.show()
