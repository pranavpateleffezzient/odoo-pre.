class test1():
    def a(self):
        print("test 1")

class test2(test1):
    def b(self):
        print("test 2")

c = test2()
c.a()
c.b()