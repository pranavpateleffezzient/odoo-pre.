# Input: a = 1, b = -1, flag = False
# Output: True

# Input: a = -182, b = -9121, flag = True
# Output: True

# Input: a = 5, b = 3, flag = True
# Output: False

def enter_num(a,b):
    if(a >= 0 and b >= 0) or (a <= 0 and b <= 0) :
        print("true")
    else:
        print("false")

enter_num(int(input("Enter value a :- ")),int(input("Enter value b :- ")))