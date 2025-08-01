def enter_num(num, revers):
    for i in range(1,10+1):
     if(revers == True or revers == "yes"):
        print(num ,"*", 11-i,"=",(num* (11-i)))
     else:
       print(num ,"*", i,"=",(num*i))

enter_num(int(input("Enter int number :- ")),input("Enter reverse :- "))