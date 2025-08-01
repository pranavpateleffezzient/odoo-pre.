from itertools import count


def substring_replace():
    a = ['GeeksforGeeks', 'is', 'Best', 'For', 'Geeks', 'And', 'Computer Science']
    b = [['Geeks', 'Gks'], ['And', '&'], ['Computer', 'Comp']]

    res = []
    for i in a:
        for old,new in b:
            if old in i:
                i = i.replace(old,new)
        res.append(i)


    print(res)

substring_replace()


def substring_find(string_list):
    if len(string_list) <= 1:
        return string_list

    string_list.sort(key=len)
    current_str = string_list.pop(0)

    r_str = substring_find(string_list)

    for s in r_str:
        if current_str in s:
            return r_str

    r_str.append(current_str)
    return r_str

input_list = ["Gfg", "Gfg is best", "Geeks", "for", "Gfg is for Geeks"]
result = substring_find(input_list)
print("Filtered list:", result)

def sort_by_substring():
    test_list = ["Good at 4", "Wake at 7", "Work till 6", "Sleep at 11","jay hind 15"]
    subord_list = ["11","15","7", "4", "6"]
    tem =[]

    for i in subord_list:
        for j in test_list:
            if i in j:
                tem.append(j)
    print(tem)
sort_by_substring()


# def generate_sublists(arr):
#     result = []
#
#     def helper(index, path):
#         if index == len(arr):
#             result.append(path)
#             return
#
#         helper(index + 1, path + [arr[index]])
#         helper(index + 1, path)
#
#     helper(0, [])
#     return result
#
#
# a = [1, 2, 3]
# res = generate_sublists(a)
# print("All sublists (subsequences):", res)

def generate_sublists(arr):
    result = []

    def helper(index,path):
        if index == len(arr):
            result.append(path)
            return

        helper(index + 1,path + [arr[index]])
        helper(index+1,path)
    helper(0,[])
    return result
a = [1, 2, 3]
res = generate_sublists(a)
print("All sublists (subsequences):", res)

def generate_combinations():
    list = [1,2,3]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                if i !=j and k != i and j !=k:
                    print([list[i],list[j],list[k]])


generate_combinations()

def decode():
    a = ['Gfg', 'is', 'best']
    b = [0, 1, 2, 1, 0, 0, 0, 2, 1, 1, 2, 0]

    res = []
    for idx in b:
        res.append(a[idx])
    print(res)

decode()

str = 'mohit'
str2 = list(str)
str2.reverse()
final = ''.join(str2)
print(str2)

s = "geeks4feeks is No. 1 4 geeks"
count = 0

for i in s:
    if i.isdigit():
        count += 1

print(count)
