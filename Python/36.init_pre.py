class company:
    company_name = "abc.ltd"

    def __init__(self,name,age,num,marks):
        self.name = name
        self.age = age
        self.num = num
        self.marks = marks

    @staticmethod
    def hello():
        print("hello world")

    @staticmethod
    def test():
        print("test 1")



a = company("abc",21,2564791,96)
print(a.name,a.age,a.num,a.marks)
a.hello()
a.test()


