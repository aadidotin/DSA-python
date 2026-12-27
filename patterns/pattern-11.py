n = 4

for i in range(n):
    for j in range(i + 1):
        print(f"{(i + j + 1) % 2} ", end="")
    print("")
