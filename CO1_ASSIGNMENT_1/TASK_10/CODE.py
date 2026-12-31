import math

sizes = [1000, 10000, 100000, 1000000]

for n in sizes:
    print("\nRecords:", n)
    print("Linear operations:", n)
    print("Binary operations:", math.ceil(math.log2(n)))
    print("Hash operations: Approximately 1")
