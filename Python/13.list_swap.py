def list_swap():
    list = [0,4,45,65,1,2]

    listfirst = list[0]
    listlast =list[-1]

    list[0]=listlast
    list[-1] = listfirst
    print(list)

list_swap()

def find_list():
    list = [0,4,45,65,1,2]


    print( 0 in list)

find_list()