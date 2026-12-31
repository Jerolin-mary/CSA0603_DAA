import time

def linear(a, key):
    for i in range(len(a)):
        if a[i] == key:
            return i
    return -1

def binary(a, low, high, key):
    if low > high:
        return -1
    mid = (low + high) // 2
    if a[mid] == key:
        return mid
    if key < a[mid]:
        return binary(a, low, mid-1, key)
    return binary(a, mid+1, high, key)

def hashing(table, key):
    return table.get(key, -1)

for n in [1000, 10000, 100000, 1000000]:
    a = list(range(n))
    table = {x: x for x in a}
    key = n - 1

    print("\nDataset:", n)

    start = time.perf_counter()
    print("Linear:", linear(a, key))
    print("Time:", time.perf_counter() - start)

    start = time.perf_counter()
    print("Binary:", binary(a, 0, n-1, key))
    print("Time:", time.perf_counter() - start)

    start = time.perf_counter()
    print("Hash:", hashing(table, key))
    print("Time:", time.perf_counter() - start)
