n = 4

output = 1
for i in range(n):
    for j in range(i + 1):
        print(f"{output} ", end="")
        output += 1
    print("")
