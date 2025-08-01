# solution 1

# test_list = ["gfgBest", "forGeeks", "andComputerScience"]
# print("The original list : " + str(test_list))
#
# res = []
#
# for ele in test_list:
#     temp = [[]]
#     for char in ele:
#
#         if char.isupper():
#             temp.append([])
#
#         temp[-1].append(char)
#
#     res.append(' '.join(''.join(ele) for ele in temp))
#
# print("The space added list of strings : " + str(res))

#solutio 2
sen = ["ggfERs", "RssdTts", "iAmOkay?"]
newSen = []
for s in sen:
    print(s)
    word = ""
    for c in s:
        if c.isupper():
            word = word + " " + c
        else:
            word = word + c
    else:
            newSen.append(word)
else :
    print(newSen)



