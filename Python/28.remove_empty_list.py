def remove_list():
    a = [[1, 2], [], [3, 4], [], [5]]
    while [] in a:
        a.remove([])
    print(a)

remove_list()

