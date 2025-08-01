class a():
    def x(self):
        print("x")

class b():
    def y (self):
        print("y")

class c(a,b):
    def z(self):
        print("z")

test  = c()
test.x()
test.y()
test.z()