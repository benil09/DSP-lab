# Write a program to genarate a signal x(n) having finite duration using u(n)

import numpy as np
import matplotlib.pyplot as plt

#Time axis (discrete)
t = np.arange(-10,20)

# Unit step signal
u = lambda n: np.where(n >= 0, 1, 0)

# Finite duration signal
# x(n) = u(n-2) - u(n-8)
x = u(t - 2) - u(t - 8)

#plotting 

plt.stem(t,x)
plt.xlabel("t")
plt.ylabel("x(n)")
plt.title("Finite duration signal using unit step")
plt.grid(True,alpha=0.3)
plt.show()




