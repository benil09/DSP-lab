import numpy as np
import matplotlib.pyplot as plt

# Time axis

t = np.arange(-10,11)

# Unit Step

u = lambda n: np.where(n>=0,1,0)

# shift value
k=3

#flip
y = u(-t)


#shift
x= u(-(t-k))

plt.figure(figsize=(8,6))


#plotting
plt.subplot(2,1,1)
plt.stem(t,y)
plt.xlabel("t")
plt.ylabel("y(t)")
plt.title("flipped signal")
plt.grid(True,alpha=0.3)

plt.subplot(2,1,2)
plt.stem(t,x)
plt.xlabel("t")
plt.ylabel("x(t)")
plt.title("flipped and then shifted")
plt.grid(True,alpha=0.3)


plt.tight_layout()
plt.show()