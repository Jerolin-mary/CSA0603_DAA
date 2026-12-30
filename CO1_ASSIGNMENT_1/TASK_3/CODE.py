import time
def hash_search(table, key):
    return table.get(key, "Not Found")
data = {i: "Student_" + str(i) for i in range(1000)}
start = time.perf_counter()
result = hash_search(data, 999)
elapsed = (time.perf_counter()-start)*1000
print("Result:", result)
print("Time:", round(elapsed, 6), "ms")
