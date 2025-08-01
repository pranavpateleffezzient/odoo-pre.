def convert_list_to_string():
    list=["raj","is","boy"]
    str = "".join(list)
    print(str)

convert_list_to_string()

def convert_string_to_list():
    str  = "raj is boy"
    list = str.split(" ")
    print(list)

convert_string_to_list()

def convert_int_to_list():
    num = 123456789
    digit_list = [int(digit) for digit in str(num)]
    print(digit_list)

convert_int_to_list()



