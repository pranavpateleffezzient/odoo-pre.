class a():
    def x(self):
        print("xx")

class b(a):
    def y (self):
        print("yy")

class c(b):
    def z(self):
        print("zz")

test  = c()
test.x()
test.y()
test.z()