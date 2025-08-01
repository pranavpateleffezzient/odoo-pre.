class Query:
    def __init__(self, data):
        self.data = data
        self.operations = []

    def filter(self, func):
        self.operations.append(lambda data: filter(func, data))
        return self

    def map(self, func):
        self.operations.append(lambda data: map(func, data))
        return self

    def limit(self, count):
        self.operations.append(lambda data: list(data)[:count])
        return self

    def execute(self):
        result = self.data
        for operation in self.operations:
            result = operation(result)
        return list(result)

data = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 20},
    {"name": "Carol", "age": 27}
]

query = Query(data)

result = (
    query
    .filter(lambda x: x['age'] > 25)
    .map(lambda x: x['name'])
    .limit(2)
    .execute()
)

print(result)
