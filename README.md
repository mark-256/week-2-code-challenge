# Coffee Shop Management System

A Python-based coffee shop management system that models relationships between customers, orders, and coffees. This project demonstrates object-oriented programming concepts with classes for Customer, Order, and Coffee, including validation, relationships, and aggregate methods.

## Features

- **Customer Management**: Create customers with name validation (1-15 characters)
- **Coffee Tracking**: Manage different coffee types with name validation (minimum 3 characters)
- **Order Processing**: Handle orders with price validation ($1.00 - $10.00)
- **Relationship Queries**: Find orders by customer/coffee, unique customers/coffees
- **Analytics**: Calculate number of orders and average prices for coffees
- **Most Aficionado**: Identify the customer who spent the most on a specific coffee

## Installation

1. Clone this repository
2. Navigate to the coffee_shop directory
3. Install dependencies using pipenv:

```bash
pipenv install
```

## Usage

### Basic Usage

```python
from coffee_shop.customer import Customer
from coffee_shop.coffee import Coffee
from coffee_shop.order import Order

# Create a customer
customer = Customer("Alice")

# Create a coffee
coffee = Coffee("Latte")

# Create an order
order = customer.create_order(coffee, 5.50)

# Query relationships
print(customer.orders())  # List of customer's orders
print(coffee.customers())  # List of customers who ordered this coffee
print(coffee.average_price())  # Average price of this coffee
```

### Finding Most Aficionado

```python
from coffee_shop.customer import Customer

# Find customer who spent most on a coffee
top_customer = Customer.most_aficionado(coffee)
```

## Classes Overview

### Customer

- Properties: name (validated string, 1-15 chars)
- Methods:
  - `orders()`: Returns all orders for this customer
  - `coffees()`: Returns unique coffees ordered
  - `create_order(coffee, price)`: Creates a new order
  - `most_aficionado(coffee)`: Class method to find top spender on a coffee

### Coffee

- Properties: name (validated string, min 3 chars)
- Methods:
  - `orders()`: Returns all orders for this coffee
  - `customers()`: Returns unique customers who ordered
  - `num_orders()`: Returns total number of orders
  - `average_price()`: Returns average price of orders

### Order

- Properties:
  - customer (Customer instance)
  - coffee (Coffee instance)
  - price (float, 1.0-10.0)
- Maintains a class-level list of all orders

## Testing

Run the test suite using pytest:

```bash
pipenv run pytest
```

Tests cover:

- Property validations
- Relationship methods
- Aggregate calculations
- Edge cases

## Project Structure

```
coffee_shop/
├── coffee.py          # Coffee class
├── customer.py        # Customer class
├── order.py           # Order class
├── debug.py           # Debugging utilities
├── Pipfile            # Python dependencies
├── Pipfile.lock       # Locked dependencies
└── tests/
    ├── test_coffee.py
    ├── test_customer.py
    └── test_order.py
```

## Dependencies

- Python 3.x
- pipenv (for dependency management)

This project is part of a coding challenge demonstrating OOP principles in Python.
