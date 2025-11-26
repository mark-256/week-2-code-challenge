import pytest
from coffee import Coffee
from customer import Customer
from order import Order


def setup_function():
    Order.all = []


def test_coffee_initialization_valid():
    c = Coffee("Latte")
    assert c.name == "Latte"


def test_invalid_coffee_name():
    with pytest.raises(Exception):
        Coffee("Hi")  

    with pytest.raises(Exception):
        Coffee(123)  


def test_coffee_orders_empty_initially():
    latte = Coffee("Latte")
    assert latte.orders() == []


def test_coffee_orders_relationship():
    latte = Coffee("Latte")
    cust = Customer("Zoe")
    o1 = cust.create_order(latte, 5)

    assert latte.orders() == [o1]


def test_coffee_customers_unique():
    latte = Coffee("Latte")
    a = Customer("Abe")
    b = Customer("Ben")

    a.create_order(latte, 4.5)
    a.create_order(latte, 3.0)
    b.create_order(latte, 8.0)

    customers = latte.customers()
    assert len(customers) == 2
    assert set(customers) == {a, b}


def test_num_orders():
    latte = Coffee("Latte")
    c = Customer("Chris")
    c.create_order(latte, 5)
    c.create_order(latte, 6)

    assert latte.num_orders() == 2


def test_average_price():
    latte = Coffee("Latte")
    c = Customer("Chris")
    c.create_order(latte, 5)
    c.create_order(latte, 7)

    assert latte.average_price() == 6 


def test_average_price_no_orders():
    latte = Coffee("Latte")
    assert latte.average_price() == 0
