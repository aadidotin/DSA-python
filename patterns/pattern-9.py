n = 4

for i in range(2 * n):
    space = (n - i - 1) if i < n else (i - n)
    size = (2 * i + 1) if i < n else (2 * (n - space) - 1)
    print("  " * space, end="")
    print("* " * size)
