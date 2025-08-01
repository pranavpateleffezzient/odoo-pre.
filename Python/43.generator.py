def my_gen():
    yield 1
    yield 2
    yield 3

for val in my_gen():
    print(val)

def even_numbers(limit):
    num = 0
    while num <= limit:
        yield num 
        num += 2

for val in even_numbers(6):
    print(val)
