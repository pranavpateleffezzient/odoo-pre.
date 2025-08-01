class Poduct:
    def __init__(self,name,price,discout):
        self.name = name
        self.price = price
        self.discout = discout

    def final_price(self):
        self.final_value = self.price - self.discout
        return print(f'{self.name} :- {self.final_value}')



test = Poduct("Mobile",20000,1000)
test.final_price()