import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# Parameters
N = 25              # Number of taps (Filter length)
cutoff = 0.5        # Cutoff frequency as a fraction of Nyquist (0.5 * pi)

# 1. Design using Rectangular Window
# 'boxcar' is the name for a rectangular window
taps_rect = signal.firwin(N, cutoff, window='boxcar')

# 2. Design using Hamming Window
taps_hamming = signal.firwin(N, cutoff, window='hamming')

# --- Visualization ---

# Calculate frequency response
w1, h1 = signal.freqz(taps_rect)
w2, h2 = signal.freqz(taps_hamming)

plt.figure(figsize=(10, 6))

# Plotting Magnitude Response
plt.plot(w1/np.pi, 20 * np.log10(abs(h1)), label='Rectangular Window',linestyle='--')
plt.plot(w2/np.pi, 20 * np.log10(abs(h2)), label='Hamming Window', linewidth=1)

plt.title('Comparison of 25-Tap FIR Low Pass Filters')
plt.xlabel('Normalized Frequency (x $\pi$ rad/sample)')
plt.ylabel('Magnitude (dB)')
plt.axvline(cutoff, color='pink', linestyle='--', label='Cutoff Frequency')
plt.grid(True)
plt.legend()
plt.ylim([-80, 5])
plt.show()

# Print Coefficients for the Hamming Window
print("First 5 Coefficients (Hamming):", taps_hamming[:5])