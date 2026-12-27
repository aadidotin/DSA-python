n = 4

for i in range(2 * n - 1):
    size = (i + 1) if i < n else (2 * n - i - 1)
    print("* " * size)
