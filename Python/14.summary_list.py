def summary_list():
    list = [0,4,45,65,1,2]
    result = 0
    for item in list:
        result += item
    final_result = result/len(list)
    print(final_result)
    print((int(final_result)))

summary_list()

# how to find null vaslue in list

def nullfind_list():
    a=[(1,),(256,4),(4,),(),(4,78),()]
    print(list(filter(None,a)))
nullfind_list()