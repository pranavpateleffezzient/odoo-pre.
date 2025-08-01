from functools import reduce

class tax_calc:
    def __init__(self,data):
        self.data = data

    def map(self):
        return list(map(lambda a : a+ (a * (18/100)),self.data))

a = tax_calc([100,200,300])
print(a.map())

class student_result:
    def __init__(self,data):
        self.data = data

    def result(self):
        return list(filter(lambda a : a >= 40,self.data))

b = student_result([55, 22, 78, 12, 49])
print(b.result())

class get_total():
    def __init__(self,data):
        self.data = data

    def final_total(self):
        return reduce(lambda x,y : x + y,self.data )

c= get_total([55, 22, 78, 12, 49])
print(c.final_total())