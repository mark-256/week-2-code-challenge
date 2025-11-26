from customer import Customer
from coffee import Coffee


alice = Customer("Alice")
bob = Customer("Bobby")


latte = Coffee("Latte")
mocha = Coffee("Mocha")


alice.create_order(latte, 5.0)
alice.create_order(mocha, 6.0)
bob.create_order(latte, 7.5)

print("Alice coffees:", [c.name for c in alice.coffees()])
print("Latte customers:", [c.name for c in latte.customers()])
print("Latte num_orders:", latte.num_orders())
print("Latte avg price:", latte.average_price())
print("Most aficionado for Latte:", Customer.most_aficionado(latte).name)
