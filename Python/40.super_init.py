class a():
    def __init__(self):
        print("a == init")

class b(a):
    def __init__(self):
        print("b == init")
        super().__init__()
c= b()