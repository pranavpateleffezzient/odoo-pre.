# form vaildation
def auth():
    def wreapper(func):
        def inner(k):
            if k.get("name") == "mohit":
                print(f"your name :- {k['name']}")
                return func(k)
            else:
                print("sorry")
                return None
        return inner
    return wreapper


user = {"name":"mohit"}

@auth()
def sucssfull(dict):
    print("Thank you for logging")

sucssfull(user)

# Time
import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Executed in {end - start:.4f} seconds")
        return result
    return wrapper

@timer
def long_task():
    time.sleep(2)
    print("Task finished")

long_task()

# 🔹 Class-Based Decorators

class deco:
    def __init__(self,fun):
        self.fun = fun
        self.count = 0

    def __call__(self):
        self.count += 1
        return self.fun()

@deco
def test():
    print("hello")

test()