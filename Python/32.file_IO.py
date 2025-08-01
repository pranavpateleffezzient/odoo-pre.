# read file in python.
def file_io():
    f = open("test.txt")
    print(f.read())
    f.close()

# write file in python. ==> if file not exists in that case first create file and then write.
def file_write():
    str = 'hi, your test is complete.'
    f = open("test.txt", 'w')
    f.write(str)
    f.close()

# append file data in python.
def file_append():
    str = 'hi, your test is complete.'
    f = open("test.txt", 'a')
    f.write(str)
    f.close()

file_io()
file_write()
file_append()