import math

n = 1000
k = 0

while n > 1:
    n = n // 2
    k += 1

print("Number of iterations:", k)
print("Time Complexity: O(log n)")
