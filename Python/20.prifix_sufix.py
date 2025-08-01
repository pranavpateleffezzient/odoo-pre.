def prifix_sufix():
    prifix= "gee"
    list = ["geeks", "geeksforgeeks", "geeky", "geek", "apple", "banana"]
    count =0
    for item in list:
        if item.startswith(prifix):
            count += 1

    print(count)

prifix_sufix()

def prifix_sufix2():
    sufix= "ks"
    list = ["geeks", "geeksforgeeks", "geeky", "geek", "apple", "banana"]
    count =0
    for item in list:
        if item.endswith(sufix):
            count += 1

    print(count)

prifix_sufix2()