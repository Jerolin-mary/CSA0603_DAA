import time

sizes = [1000, 10000, 100000, 1000000]

for n in sizes:
    a = list(range(n))
    key = n - 1

    start = time.perf_counter()
    for x in a:
        if x == key:
            break
    linear_time = time.perf_counter() - start

    start = time.perf_counter()
    low, high = 0, n-1
    while low <= high:
        mid = (low + high) // 2
        if a[mid] == key:
            break
        elif key < a[mid]:
            high = mid-1
        else:
            low = mid+1
    binary_time = time.perf_counter() - start

    table = {x: x for x in a}
    start = time.perf_counter()
    table.get(key)
    hash_time = time.perf_counter() - start

    print(n, linear_time, binary_time, hash_time)
