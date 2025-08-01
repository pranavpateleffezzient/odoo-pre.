def decreasing_int(num):
    for i in range(num + 1):
        print("num",(num-i))

# decreasing_int(int(input("Enter number :- ")))

                                                # fact also like:- 5 = 5*4*3*2*1 = 120

def decreasing_int(num):
    result = 1
    for i in range(1,num + 1):
        result *= i 
    print("num",result)

# decreasing_int(int(input("Enter number :- ")))

                                                    # that also do with recursive

def decreasing_int(num):
    if num == 0 or num == 1:
        return 1
    return num * decreasing_int(num - 1)

print(decreasing_int(int(input("Enter number :- "))))

   

