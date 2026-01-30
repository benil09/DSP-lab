import numpy as np
import matplotlib.pyplot as plt

# Time axis
t = np.arange(-10, 10, 0.1)

# 1. Unit Step Signal
u = np.where(t >= 0, 1, 0)

# 2. Unit Impulse Signal (approximation)
impulse = np.zeros_like(t)
impulse[t == 0] = 1

# 3. Ramp Signal
ramp = np.where(t >= 0, t, 0)

# 4. Exponential Signal
a = 0.3
exp_signal = np.exp(a * t)

# 5. Sinusoidal Signal
sin_signal = np.sin(2 * np.pi * 0.2 * t)

# Plotting
plt.figure(figsize=(12, 10))

plt.subplot(3, 2, 1)
plt.plot(t, u)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.title("Unit Step Signal")
plt.grid(True)

plt.subplot(3, 2, 2)
plt.plot(t, impulse)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.title("Unit Impulse Signal")
plt.grid(True)

plt.subplot(3, 2, 3)
plt.plot(t, ramp)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.title("Ramp Signal")
plt.grid(True)

plt.subplot(3, 2, 4)
plt.plot(t, exp_signal)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.title("Exponential Signal")
plt.grid(True)

plt.subplot(3, 2, 5)
plt.plot(t, sin_signal)
plt.xlabel("Time")
plt.ylabel("amplitude")
plt.title("Sinusoidal Signal")
plt.grid(True)

plt.tight_layout()
plt.show()