# Input :- mohit
# output :- mht ==> even index value

def enter_str(text):
    value=''
    for i in  range(0,len(text),2):
        value += text[i]
    print("your string :- ", value)

enter_str(input("Enter your string data or int data :- "))