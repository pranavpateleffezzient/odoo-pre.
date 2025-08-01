def split_prefix():
    test_list = ["geeksforgeeks", "best", "geeks", "and", "geeks", "love", "CS"]
    res = []
    for i in test_list:
        if i.startswith("geeks"):
            res.append([i])
        else:
            res[-1].append(i)
    print(res)

split_prefix()

li = ["Hello   world", "   Python is  great  ", "   Extra  spaces here  "]

# Remove multiple spaces in each string using split and join
c = [' '.join(string.split()) for string in li]

print(c)