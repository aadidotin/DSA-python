n = 4

# for i in range(n):
#     for j in range(n):
#         if n - i - 1 <= j:
#             print("* ", end="")
#         else:
#             print("  ", end="")
#     for k in range(n - 1):
#         if i > k:
#             print("* ", end="")
#         else:
#             print("  ", end="")
#     print("")


for i in range(n):
    for j in range(2 * n - 1):
        if (n - i - 1 <= j and j < n) or (j >= n - 1 and i - 1>= j - n):
            print("* ", end="")
        else:
            print("  ", end="")
    print("")
