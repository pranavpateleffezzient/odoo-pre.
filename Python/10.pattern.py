#     *
#    ***
#   *****
#  *******
# *********

def pattern_01():
    n = 5 
    for i in range(1,n+1) :
        print(" "*(n-i),end="")
        print("*"*(2*i-1))
       
pattern_01()

#       A                                
#      A B 
#     A B C               
#    A B C D 
#   A B C D E 

#       ||
#       \/           do that you can remover alph= 65 in loop
         
#       A 
#      B C 
#     D E F 
#    G H I J 
#   K L M N O 

def pattern_02():
    n = 5
    alph = 65
    
    for i in range(0,n):
        print(" "*(n-i),end=" ")
        for j in range(0,i+1):
            print(chr(alph),end=" ")
            alph += 1
        alph = 65
        print()

pattern_02()


def pattern_03():
    n = 5
    # alph = 65

    for i in range(0, n):
        print(" " * (n - i), end=" ")
        for j in range(0, i + 1):
            print(i, end=" ")
            i +=1
            # alph += 1
        # alph = 65
        print()

pattern_03()

def pattern_04():
    n = 5
    for i in range(0,n+1):
        print(" "*(n-i),end=" ")
        for j in range(1,i+1):
            print(j,end=" ")
        print()

pattern_04()

def pattern_05():
    rows = 5

    for i in range(1, rows + 1):
        for j in range(rows - i):
            print(" ", end="")

        for j in range(2 * i - 1):
            if j == 0 or j == 2 * i - 2 or i == rows:
                print("*", end="")
            else:
                print(" ", end="")
        print()

pattern_05()

def pattern_06():
    n = 5
    for i in range(1,n+1):
        print("*"*i)

pattern_06()

def pattern_07():
    n =5
    for i in range(1,n+1):
        print(" "*(n-i),end=" ")
        print("*"*i)

pattern_07()

# if you can revers any pattern yo do your first loop range that = rang(n/n+1,0,-1)

def pattern_08():
    n = 5
    for i in range(n,0,-1):
        print(" "*(n-i),end=" ")
        for j in range(0, 2*i-1):
            if j ==0 or i==n or j == 2*i-2:
                print("*", end="")
            else:
                print(" ", end="")
        print()

pattern_08()