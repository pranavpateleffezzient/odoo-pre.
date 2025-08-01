import random


def random_value():
    list=[45,56,78,12,4,6,3,4,8,56,89]
    value = random.choice(list)
    print(value)

random_value()

def remove_none_value():
    a=[45,8,9,45,23,45,5,12,9,45,3,None,45,None,78]
    print(list(filter(None,a)))

remove_none_value()