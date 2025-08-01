def find_word():
    f = open("test.txt", "r")
    if "hi" in f.read():
        print(True)
    else:
        print(False)

find_word()