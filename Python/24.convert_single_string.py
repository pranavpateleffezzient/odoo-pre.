def convert_string():
    a = [['g', 'f', 'g'], ['i', 's'], ['b', 'e', 's', 't']]
    str = ""
    for x in a:
        str += ''.join(x)
    print(str)
convert_string()