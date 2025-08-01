# test_dict = {'gfg': [5, 6, 7, 8],
#              'is': [10, 11, 7, 5],
#              'best': [6, 12, 10, 8],
#              'for': [1, 2, 5]}
# seta= set()
# list =[]
# for i in test_dict.values():
#      for j in i:
#          seta.update(i)
#
# list.extend(seta)
# list.sort()
#
# print(list)
from substring_replace import result

dict = {} # initialize empty dictionary

a = ['bat', 'nat', 'tan', 'ate', 'eat', 'tea']

# Iterate through each word
for word in a:
    sort_word = ''.join(sorted(word))

    if sort_word in dict:
        dict[sort_word].append(word)
    else:
        dict[sort_word] = [word]

res = list(dict.values())
print(res)

test_dict = {'c': [3], 'b': [12, 10], 'a': [19, 4]}
dict = { k : sorted(v) for k,v in sorted(test_dict.items())}
print(dict)

test_dict = {'Gfg' : [6, 7, 4], 'best' : [7, 6, 5]}
dict = { k : sum(v) for k,v in test_dict.items()}
print(dict)

test_list = [
    {"Gfg": [6, 7, 8], "is": 9, "best": 10},
    {"Gfg": [2, 0, 3], "is": 11, "best": 19},
    {"Gfg": [4, 6, 9], "is": 16, "best": 1}
]

result = []
tem = []

for i in test_list:
    tem.append(i["Gfg"])
tem.sort()

for j in tem:
    for i in test_list:
        if i["Gfg"] == j:
            result.append(i)

print(result)
