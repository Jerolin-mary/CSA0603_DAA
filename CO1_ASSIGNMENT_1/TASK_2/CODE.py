import time
def binary_search(data, low, high, key):
    comparisons = 0
    if low > high:
        return -1, comparisons
    mid = (low + high) // 2
    comparisons += 1
    if data[mid] == key:
        return mid, comparisons
    comparisons += 1
    if key < data[mid]:
        result, count = binary_search(
            data, low, mid-1, key )
    else:
        result, count = binary_search(
            data, mid+1, high, key )
    return result, comparisons + count
sizes = [1000, 10000, 100000, 1000000]
for n in sizes:
    data = list(range(1000000, 1000000+n))
    data.sort()
    key = data[-1]
    start = time.perf_counter()
    result, count = binary_search(
        data, 0, n-1, key )
    end = time.perf_counter()
    elapsed = (end-start)*1000

    print("\nDataset Size:", n)
    print("Result:", result)
    print("Comparisons:", count)
    print("Execution Time:", round(elapsed, 6), "ms")
