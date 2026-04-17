# WAP to find out circular convolution of two sequence having different length


x = [0, 1, 2, 3, 4]
y = [0, 1, 1, 0, 0]

n = max(len(x), len(y))

# Zero padding
x = x + [0] * (n - len(x))
y = y + [0] * (n - len(y))

# Initialize result
result = [0] * n

# Circular convolution
for i in range(n):
    for j in range(n):
        result[i] += x[j] * y[(i - j + n) % n]

print("Circular Convolution:", result)
