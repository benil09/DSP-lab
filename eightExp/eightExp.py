# WAP to implement overlap add algorithm for filtering a long data sequence

import numpy as np

def overlap_add(x, h, N):
    """
    Overlap-add method for filtering a signal x with filter h using block size N.
    x: Input signal (long)
    h: Impulse response (filter)
    N: Block size (block length for each segment of x)
    """
    M = len(h)
    L = N  # block length

    # Precompute FFT of filter (zero-padded)
    h_fft = np.fft.fft(h, n=N + M - 1)

    # Output length
    y_len = len(x) + M - 1
    y = np.zeros(y_len)

    # Process blocks
    for i in range(0, len(x), L):
        # Take block of input
        x_block = x[i:i + L]

        # Zero-pad block to length N+M-1
        x_block_padded = np.zeros(N + M - 1)
        x_block_padded[:len(x_block)] = x_block

        # FFT of block
        X = np.fft.fft(x_block_padded)

        # Multiply in frequency domain
        Y = X * h_fft

        # IFFT to get time-domain result
        y_block = np.fft.ifft(Y).real

        # Overlap-add to output with boundary handling
        end = min(i + N + M - 1, y_len)
        valid_length = end - i
        y[i:end] += y_block[:valid_length]

    return y

# Example usage
if __name__ == "__main__":
    x = np.array([1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 1, 1, 2, 1, 3])
    h = np.array([1, 2, 1])
    N = 5 # Block size
    
    y_filtered = overlap_add(x, h, N)
    print("Input x:", x)
    print("Filter h:", h)
    print("Filtered output y:", y_filtered)
    
    # Verification using standard linear convolution
    y_linear = np.convolve(x, h)
    print("Standard convolution result:", y_linear)
    
    if np.allclose(y_filtered, y_linear):
        print("\nOverlap-add result matches linear convolution!")
    else:
        print("\nResults do not match.")