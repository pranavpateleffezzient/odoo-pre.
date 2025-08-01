users = [
  {"name": "Amit", "age": 22},
  {"name": "Neha", "age": 19},
  {"name": "Pranav", "age": 25}
]

def filter_data(user):
    for i in user:
          if i["age"] < 21:
              print(i["name"])

filtered = list(filter(lambda u: u["age"] < 21, users))
for i in filtered:
    print(i["name"])

# filter_data(users)
user = [
  {"name": "Amit", "age": 22},
  {"name": "Neha", "age": 19},
  {"name": "Pranav", "age": 25}
]

class Student:
    def __init__(self, data):  # Use __init__ to receive data
        self.data = data

    def mapdata(self):
        return list(map(lambda a: a >= 40, self.data))

    def filterdata(self):
        return list(filter(lambda a: a >= 40, self.data))


# Sample data: list of student marks
marks = [35, 70, 20, 90, 45]

a = Student(marks)
print(a.mapdata())
print(a.filterdata())

