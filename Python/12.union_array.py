def union():
    array1= []
    array2= []
    for i in range(2):
        array1.append(int(input("Enter your 1 number: ")))
        array2.append(int(input("Enter your 2 number: ")))

    set1 = set(array1)
    set2 = set(array2)

    union_set = set1.union(set2)

    print(array1)
    print(array2)
    print(union_set)

union()