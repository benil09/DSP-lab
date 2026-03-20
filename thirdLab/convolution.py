import numpy as np
import matplotlib.pyplot as plt

# range of n
n = np.arange(-5, 15)

# unit step function
def u(n):
    return np.where(n >= 0, 1, 0)

# impulse response
def h(n):
    return (0.5)**n * u(n) - (0.5)**(n-3) * u(n-3)

def x(n):
    x_vals = np.zeros(len(n),d_type=float)
    x_vals[n == 0] = 2
    
    x_vals[n == 1] = 1
    x_vals[n == 3] = -1
    x_vals[n == -2] = 1
    return x_vals


x_vals = x(n)
h_vals = h(n)
# manual convolution using loops
nx = len(x_vals)
nh = len(h_vals)
y = np.zeros(nx + nh - 1)

for i in range(nx):
    for j in range(nh):
        y[i + j] += x_vals[i] * h_vals[j]

# new index range for convolution output
ny = np.arange(n[0] + n[0], n[-1] + n[-1] + 1)

# display values
for i in range(len(ny)):
    print(f"n={ny[i]}, y={y[i]}")


# subplot for input, impulse response, and output signals
plt.subplot(3,1,1)
plt.stem(n, x_vals)
plt.xlabel("n")
plt.ylabel("x(n)")
plt.title("Input Signal")
plt.grid(True)

# plot impulse response
plt.subplot(3,1,2)
plt.stem(n, h_vals)
plt.xlabel("n")
plt.ylabel("h(n)")
plt.title("Impulse Response")
plt.grid(True)


plt.subplot(3,1,3)
plt.stem(ny, y)
plt.xlabel("n")
plt.ylabel("y(n)")
plt.title("Output Response y(n)")
plt.grid(True)

plt.tight_layout()
plt.show()