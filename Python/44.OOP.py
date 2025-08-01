from abc import ABC,abstractmethod

#  inheritance
class car:
    brand = "abc"
    age = 20

    def start(self,a):
        print("start car")

    def stop(self):
        print("stop")

a = car()
# a.start()
a.stop()

#  polymorphism

class bike(car):

    def start(self,a):
        print("start bike")

bikestart = bike()
bikestart.start("asas")

class Myrange:
    def __init__(self,start,end):
        self.start = start
        self.end = end
        self.current = start

    def __next__(self):
        if self.current >= self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value

    def __iter__(self):
        return self

r = Myrange(10,20)
for i in r:
    print(i)

def make_multiplier(a):
    def start(b):
        return a * b
    return start

times3 = make_multiplier(3)
print("test :- ",times3(10))

# abstrection - menas hide how show what :- ex.
# first import abc

class abc_first(ABC):
    @abstractmethod
    def test1(self):
        pass
    @abstractmethod
    def test2(self):
        pass
class abc_second(abc_first):
    def test1(self):
        print("hello")
    def test2(self):
        print("world")

xyz = abc_second()
xyz.test1()
xyz.test2()