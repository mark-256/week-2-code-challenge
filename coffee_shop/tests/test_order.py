import pytest
from order import Order
from customer import Customer
from coffee import Coffee


def setup_function():
    Order.all = []


def test_order_initialization_valid():
    c = Customer("Alice")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 5.0)

    assert o.customer == c
    assert o.coffee == coffee
    assert o.price == 5.0
    assert o in Order.all


def test_order_invalid_customer():
    coffee = Coffee("Mocha")
    with pytest.raises(Exception):
        Order("not a customer", coffee, 5)


def test_order_invalid_coffee():
    customer = Customer("Dan")
    with pytest.raises(Exception):
        Order(customer, "not coffee", 5)


def test_order_invalid_price():
    c = Customer("Alice")
    coffee = Coffee("Latte")

    with pytest.raises(Exception):
        Order(c, coffee, "bad price")

    with pytest.raises(Exception):
        Order(c, coffee, 0.5)  

    with pytest.raises(Exception):
        Order(c, coffee, 20) 


def test_order_added_to_customer():
    c = Customer("Beth")
    coffee = Coffee("Mocha")
    o = Order(c, coffee, 5)

    assert o in c.orders()


def test_order_customer_property_type_check():
    c = Customer("John")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 5)

    with pytest.raises(Exception):
        o.customer = "wrong"


def test_order_coffee_property_type_check():
    c = Customer("John")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 5)

    with pytest.raises(Exception):
        o.coffee = 99


def test_order_price_property_validation():
    c = Customer("John")
    coffee = Coffee("Latte")
    o = Order(c, coffee, 5)

    with pytest.raises(Exception):
        o.price = -10

    with pytest.raises(Exception):
        o.price = 11

    o.price = 7.5
    assert o.price == 7.5
