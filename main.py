class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.discount = 0

    def set_discount(self, percent):
        self.discount = percent

    def final_price(self):
        return self.price - (self.price * self.discount / 100)


class Cart:
    def __init__(self):
        self.items = []

    def add(self, product):
        self.items.append(product)

    def total(self):
        return sum(p.final_price() for p in self.items)

    def receipt(self):
        for p in self.items:
            print(f"{p.name}: {p.final_price()}")
        print("Jami:", self.total())


milk = Product("Sut", 9000)
bread = Product("Non", 3000)
milk.set_discount(10)

cart = Cart()
cart.add(milk)
cart.add(bread)
cart.receipt()
