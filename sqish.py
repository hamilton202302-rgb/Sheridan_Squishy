import numpy as np
import matplotlib.pyplot as plt
import scipy
from scipy.stats import norm
from fitting_functions import *

data = np.loadtxt("MCSV.csv", delimiter = ",", dtype=str)
xval = data[1:,0].astype(np.float32)
yval = data[1:,2].astype(np.float32)

print("y = ",yval)
print("x = ",xval)

params, params_cov = scipy.optimize.curve_fit(linear, xval, yval)
slope = params[0]
intercept = params[1]

print(linear(slope, xval, intercept))

###Exercise 1

x_unit = "g"
y_unit = "cm"
print(print_equation(slope, intercept, y_unit, x_unit))
# equation: y= 6.07 cm/g x + -0.01cm

###Exercise 2


plt.figure()
plt.scatter(xval, yval, label="Data")
plt.plot(xval, linear(xval, slope, intercept), label="Linear Fit")
plt.legend(loc = "best")
plt.xlabel("mass(g)")
plt.ylabel("height(cm)")
plt.show()
