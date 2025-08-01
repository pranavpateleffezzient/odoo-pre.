class person:
    age = 0

    @classmethod     # that can use for class attribute
    def test(self):
        print(self.age)

a = person()
a.age = 15
a.test()