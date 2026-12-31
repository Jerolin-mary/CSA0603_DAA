import math

sizes = [1000, 10000, 100000, 1000000]

for n in sizes:
    print("Records:", n)
    print("Linear:", n)
    print("Binary:", math.ceil(math.log2(n)))
    print("Hash:", 1)
    print()
