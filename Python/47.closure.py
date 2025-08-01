# total with closure
def test1(a):
    def abc1(b):
       return a+b
    return abc1

ab = test1(10)
print(ab(20))

# make union in set with use closure

def test2(set1):
    def abc2(set2):
        return sorted(set1.union(set2),reverse=True)
    return abc2

xyz = test2({23,45,56,78,45,10,20,10})
print(xyz({10, 45, 20, 36, 59, 5, 12, 74, 45, 10, 10, 20, 30}))

