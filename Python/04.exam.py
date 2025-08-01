# 5 4 3 2 1
#   4     4
#     3 3
#   2     2
# 1 2 3 4 5

n = 5
for i in range(n):
    for j in range(n):
        if i == 0:
            print(n - j, end=" ")
        elif i == n - 1:
            print(j + 1, end=" ")
        elif i == j:
            print(n - i, end=" ")
        elif i + j == n - 1:
            print(j + 1, end=" ")
        else:
            print(" ", end=" ")
    print()

# n =5
# for i in range(n):
#     for j in range(n):
#         if i == 0:
#             print((n-j),end=" ")
#         elif i == n-1:
#             print((j+1),end=" ")
#         elif i == j:
#             print(n-1,end=" ")
#         elif i + j == n-1:
#             print((j+1),end=" ")
#         else :
#             print(" ",end=" ")
#     print()

