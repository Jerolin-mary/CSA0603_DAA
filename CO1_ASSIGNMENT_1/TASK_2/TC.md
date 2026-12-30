Time Complexity
Binary Search repeatedly divides the sorted dataset into two halves until the required element is found.
- Best Case: O(1) – The element is found at the middle position.
- Average Case: O(log n) – The search space is repeatedly divided.
- Worst Case: O(log n) – The maximum number of divisions is performed.
- Space Complexity: O(log n) – Due to recursive function calls.
Mathematical derivation:

After every iteration, the search space becomes half of its previous size.

n / 2^k = 1

n = 2^k

k = log₂ n

Therefore, the time complexity is O(log n).

Recurrence relation:

T(n) = T(n/2) + c

Solving using the iteration method:

T(n) = T(n/2^k) + kc

Since k = log₂ n:

T(n) = T(1) + c log₂ n

Therefore:

T(n) = O(log n).
