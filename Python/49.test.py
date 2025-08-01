def count():
    with open("data.txt") as f:
      data =  f.read()
      print(data.count('odoo'))

count()