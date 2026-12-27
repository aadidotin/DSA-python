n = 4


# for i in range(n):
#     for j in range(2 * n):
#         if i >= j and j < n:
#             print(f"{j + 1} ", end="")
#         elif j >= n and 2 * n - i - 1 <= j:
#             print(f"{2 * n - j} ", end="")
#         else:
#             print("  ", end="")
#     print("")


for i in range(n):
    for j in range(n):
        if i >= j:
            print(f"{j + 1} ", end="")
        else:
            print("  ", end="")
    for k in range(n):
        if n - i - 1 <= k:
            print(f"{n - k} ", end="")
        else:
            print("  ", end="")
    print("")
