def replace_char():
    # repl_chr = '*', ret_chr = 'G'

    test_list = ['G', 'F', 'G', 'I', 'S', 'B', 'E', 'S', 'T']
    res= []
    for i in test_list:
        if 'G' in i:
         res.append(i)
        else:
          res.append("*")
    print(res)
replace_char()

# string to list ==> 
s = '["Geeks", "for", "Geeks"]'
print((s.split(' ')))
print(''.join(s.split(' ')))
