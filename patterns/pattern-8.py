n = 4


# for i in range(n):
#     for j in range(2 * n - 1):
#         if (i <= j and j < n) or (j >= n - 1 and n - i + 2 >= j):
#             print("* ", end="")
#         else:
#             print("  ", end="")
#     print("")


for i in range(n):
    for j in range(n):
        if i <= j:
            print("* ", end="")
        else:
            print("  ", end="")
    print("* " * (n - i - 1), end="")
    print("")
