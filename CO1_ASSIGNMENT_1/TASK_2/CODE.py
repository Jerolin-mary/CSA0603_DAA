def linear_count(a, key):
    count = 0
    for x in a:
        count += 1
        if x == key:
            break
    return count

def binary_count(a, low, high, key):
    if low > high:
        return 0
    mid = (low + high) // 2
    if a[mid] == key:
        return 1
    if key < a[mid]:
        return 1 + binary_count(a, low, mid-1, key)
    return 1 + binary_count(a, mid+1, high, key)

def hash_count(table, key):
    return 1 if key in table else 0
