class data:
    orders = [
        {
            "customer": "Amit",
            "products": [
                {"name": "Pen", "price": 10},
                {"name": "Book", "price": 50},
                {"name": "Bag", "price": 700}
            ]
        },
        {
            "customer": "Neha",
            "products": [
                {"name": "Notebook", "price": 60},
                {"name": "Pencil", "price": 5}
            ]
        },
        {
            "customer": "Pranav",
            "products": [
                {"name": "Laptop", "price": 50000},
                {"name": "Mouse", "price": 500}
            ]
        }
    ]

que1 = data()

def get_customers_with_expensive_products():
    result = []
    for i in que1.orders:
        if i["products"]:
            for j in i["products"]:
                if j["price"] <= 999 and j["price"] >= 100:
                    result.append(i["customer"])

    print(result)
get_customers_with_expensive_products()

def get_all_product_names():
    result = []
    for i in que1.orders:
        if i["products"]:
            for j in i["products"]:
                result.append(j["name"])

    print(result)
get_all_product_names()

def get_total_revenue():
    total = 0
    for i in que1.orders:
        if i["products"]:
            for j in i["products"]:
                total += j["price"]

    print(total)
get_total_revenue()

def get_customer_totals():
    dict = {}
    for i in que1.orders:
        total = 0
        if i["products"]:
            for j in i["products"]:
                total += j["price"]
            dict[i["customer"]] = total

    print(dict)
get_customer_totals()

def get_customers_sorted_by_spend():
    customer_spend = {}
    for i in que1.orders:
        total = 0
        if i["products"]:
            for j in i["products"]:
                total += j["price"]
            customer_spend[i["customer"]] = total
            sorted_result = dict(sorted(customer_spend.items(), key=lambda x: x[1]))
            print(sorted_result)

get_customers_sorted_by_spend()







