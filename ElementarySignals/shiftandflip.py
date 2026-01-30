# Shift u(n) by k samples and then flip it 

import numpy as np
import matplotlib.pyplot as plt

# Time axis
t = np.arange(-10,11)

#unit step signal
u = lambda n:np.where(n>=0,1,0)

k = 3
# shift
y=u(t-k);

#flip
x=u(k-t)


plt.figure(figsize=(8, 6))

# First plot
plt.subplot(2, 1, 1)
plt.stem(t, y)
plt.xlabel("n")
plt.ylabel("y(n)")
plt.title("Shifted by k Step")
plt.grid(True, alpha=0.3)

# Second plot
plt.subplot(2, 1, 2)
plt.stem(t, x)
plt.xlabel("n")
plt.ylabel("y(n)")
plt.title("Inverted u(n)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()





