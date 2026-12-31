def recurrence(n):
    if n <= 1:
        return 1
    return recurrence(n // 2) + 1

print(recurrence(1000))
