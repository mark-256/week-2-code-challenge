import pytest
from customer import Customer
from coffee import Coffee
from order import Order


def setup_function():
    # Reset global Order list before each test
    Order.all = []


def test_customer_initialization_valid():
    c = Customer("Alice")
    assert c.name == "Alice"


def test_customer_name_validation():
    with pytest.raises(Exception):
        Customer("")  

    with pytest.raises(Exception):
        Customer("ABCDEFGHIJKLMNOPQRSTUVWXYZ")  

    with pytest.raises(Exception):
        Customer(123)  


def test_customer_orders_empty_initially():
    c = Customer("Bob")
    assert c.orders() == []


def test_customer_creates_orders():
    c = Customer("Carl")
    coffee = Coffee("Latte")
    o = c.create_order(coffee, 5.0)

    assert len(c.orders()) == 1
    assert o in c.orders()
    assert o.customer is c


def test_customer_coffees_unique_list():
    c = Customer("Dina")
    latte = Coffee("Latte")
    mocha = Coffee("Mocha")

    c.create_order(latte, 5.0)
    c.create_order(latte, 6.0)
    c.create_order(mocha, 7.0)

    coffees = c.coffees()
    assert len(coffees) == 2
    assert latte in coffees
    assert mocha in coffees


def test_most_aficionado():
    alice = Customer("Alice")
    bob = Customer("Bob")
    latte = Coffee("Latte")

    alice.create_order(latte, 5)
    alice.create_order(latte, 3)
    bob.create_order(latte, 9)

    assert Customer.most_aficionado(latte) is bob


def test_most_aficionado_none():
    c = Coffee("Mocha")
    assert Customer.most_aficionado(c) is None

