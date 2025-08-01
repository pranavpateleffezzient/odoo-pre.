def starting_list():
    list = ["banana","bot","boy","mango","cat","dog","begam"," Beti"]
    result = []

    for word in list:
        trim =  word.strip()
        if trim[0] == "b" or trim[0] == "B":
            result.append(trim)
    print(result)

starting_list()