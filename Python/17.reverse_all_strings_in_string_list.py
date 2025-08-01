def reverse_all_strings_in_string_list():
    list = ["apple", "banana", "cherry", "date"]
    list2 = []

    for i in list:
        list2.append(i[::-1])

    print(list2)

reverse_all_strings_in_string_list()