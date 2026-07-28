import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = np.array([5, 10, 15, 20, 25])

print("Array A:", a)
print("Array B:", b)

print("\nDimensions:", a.ndim)
print("Shape:", a.shape)
print("Size:", a.size)

print("\nFirst element:", a[0])
print("Last element:", a[-1])

print("\nFirst three elements:", a[:3])

print("\nAddition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

print("\nSum:", np.sum(a))
print("Mean:", np.mean(a))
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))