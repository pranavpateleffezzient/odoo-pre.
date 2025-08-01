class myfirst_class:
    lang = "python" # class attribute
    fees = 1200000
    dict = {
        "mango" : 20,
        "apple" : {
            "good" : 10,
            "bad" : 20
        }
    }# class attribute

    def test(self): # self is importent beacuse that function is in class
        print(f"{self.lang} and {self.fees}")

a = myfirst_class()  # instance attribute
a.test()
print(myfirst_class.lang,myfirst_class.fees)
a.lang="java"
a.name =  "raj"
print(a.lang,a.fees,a.name)
print(a)
print(a.dict["apple"]["good"])
