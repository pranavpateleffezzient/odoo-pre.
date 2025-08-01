import random

def lists_to_dict():
    a = ["name", "age", "city"]
    b = [["Alice", 25, "New York"], ["Bob", 30, "Los Angeles"], ["Charlie", 22, "Chicago"]]
    lis= []

    for i in b:
        d = dict(zip(a,i))
        lis.append(d)

    print(lis)

lists_to_dict()

def convert_list_to_dict():
    a = [["a", 1], ["b", 2], ["c", 3]]
    result =[]
    for b in a:
            dict = {}
            dict.update({b[0]:b[1]})
            result.append(dict)

    print(result)

convert_list_to_dict()

def uncommon_elements():
    a = [[1, 2], [3, 4], [5, 6]]
    b = [[3, 4], [5, 7], [1, 2]]
    result = []
    for i in a:
        if not i in b:
            result.append(i)
    for i in b:
        if not i in a:
            result.append(i)
    print(result)

uncommon_elements()

def select_rendom_val():
    test_list = [[4, 5, 5], [2, 7, 4], [8, 6, 3]]
    list = []
    for i in test_list:
        for j in i:
            list.append(j)
    print(random.choice(list))

select_rendom_val()

def sort_list_in_list():
    a = [[5, 2, 8], [9, 1, 4], [6, 7, 3]]
    list = []
    for i in a:
        i.sort(reverse=True)
        list.append(i)
    print(list)
sort_list_in_list()

def pair_elements():
    test_list = [[4, 5, 6], [2, 4, 5], [6, 7, 5]]
    resilt = []
    # 1
    # for i in test_list:
    #     resilt.append([[i[0],i[2]],[i[1],i[2]]])
    # print(resilt)

    # 2
    for i in test_list:
        tmp = []
        for j  in range(len(i)-1):
            tmp.append([i[j],i[-1]])
            resilt.append(tmp)
    print(resilt)


pair_elements()


