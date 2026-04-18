

#WAP to implement overlap save algorithm for filtering of long data sequence

import numpy as np

def overlap_save(x, h, N):
    """
    Overlap-save method for filtering a signal x with filter h using block size N.
    x: Input signal (long)
    h: Impulse response (filter)
    N: Block size (must be >= len(h))
    """ 
    
    M = len(h)
    L = N - M + 1
    
    # Pad input signal with M-1 zeros at the beginning
    x_padded = np.concatenate((np.zeros(M - 1), x))
    
    # Pad h with zeros to length N
    h_fft = np.fft.fft(h, n=N)
    
    # Pre-allocate output signal
    # Initial estimate of output length: len(x) + M - 1
    y = []
    
    # Process blocks
    for i in range(0, len(x), L):
        # Extract block of length N
        # We take N elements from x_padded starting from i
        # If the block is shorter than N, pad it with zeros
        block = x_padded[i:i + N]
        if len(block) < N:
            block = np.concatenate((block, np.zeros(N - len(block))))
        
        # Multiply in frequency domain
        block_fft = np.fft.fft(block)
        result_fft = block_fft * h_fft
        
        # Transform back to time domain
        result_time = np.fft.ifft(result_fft).real
        
        # Save the last L points (discard the first M-1 points)
        y.extend(result_time[M - 1:])
    
    # Final output truncated to its correct length
    return np.array(y)[:len(x) + M - 1]

# Example usage
if __name__ == "__main__":
    x = np.array([1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 1, 1, 2, 1, 3])
    h = np.array([1, 2, 1])
    N = 5 # Block size
    
    y_filtered = overlap_save(x, h, N)
    print("Input x:", x)
    print("Filter h:", h)
    print("Filtered output y:", y_filtered)
    
    # Verification using standard linear convolution
    y_linear = np.convolve(x, h)
    print("Standard convolution result:", y_linear)
    
    if np.allclose(y_filtered, y_linear):
        print("\nOverlap-save result matches linear convolution!")
    else:
        print("\nResults do not match.")