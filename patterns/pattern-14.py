n = 4

char = ord("A")
for i in range(n):
    for j in range(i + 1):
        print(f"{chr(char + j)} ", end="")
    print("")
