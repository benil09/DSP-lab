# WAP to compute radix-2 DIT FFT of a sequence having length n = 8  compare  the output with the o/p of DFT

import numpy as np

# Input sequence (length = 8)
x = np.array([1, 2, 3, 4, 2, 1, 0, 1], dtype=complex)
N = 8

# -----------------------------
# DFT Function
# -----------------------------

def DFT(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N)
    return X

# -----------------------------
# Radix-2 DIT FFT Function
# -----------------------------


def FFT(x):
    N = len(x)
    if N <= 1:
        return x
    
    even = FFT(x[0::2])   # even index elements
    odd = FFT(x[1::2])    # odd index elements
    
    X = np.zeros(N, dtype=complex)
    
    for k in range(N // 2):
        W = np.exp(-2j * np.pi * k / N)
        X[k] = even[k] + W * odd[k]
        X[k + N//2] = even[k] - W * odd[k]
    
    return X

# -----------------------------
# Compute Results
# -----------------------------


dft_result = DFT(x)
fft_result = FFT(x)

# -----------------------------
# Output
# -----------------------------


print("Input Sequence:")
print(x)

print("\nDFT Output:")
print(np.round(dft_result, 3))

print("\nFFT Output:")
print(np.round(fft_result, 3))

print("\nDifference (DFT - FFT):")
print(np.round(dft_result - fft_result, 6))