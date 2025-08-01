
class GetterSetter:

    def __init__(self, a, b):
        self._a = a
        self._b = b

    @property
    def a(self):
        return self._a

    @a.setter
    def a(self, value):
        self._a = value

    @property
    def b(self):
        return self._b

    @b.setter
    def b(self, value):
        self._b = value

    def __add__(self, other):
        return self._a + self._b  # Optional: or define addition between two objects

    def __mul__(self, other):
        return self._a * self._b

c = GetterSetter(10, 20)
print("a:", c.a)
print("b:", c.b)

c.a = 30  # using setter
c.b = 40  # using setter

print("updated a:", c.a)
print("updated b:", c.b)

print("sum a + b:", c + c)  # calls __add__
print("sum a * b:", c * c)  # calls __mul__
