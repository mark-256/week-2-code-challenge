from order import Order


class Customer:

    def __init__(self, name):
        self.name = name   
        self._orders = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Customer name must be a string.")
        if not (1 <= len(value) <= 15):
            raise Exception("Customer name must be between 1 and 15 characters.")
        self._name = value

    def orders(self):
        """Return all orders belonging to this customer."""
        return self._orders

    def coffees(self):
        """Return unique list of Coffee objects this customer ordered."""
        return list({order.coffee for order in self._orders})

    def create_order(self, coffee, price):
        """Create a new order belonging to this customer."""
        new_order = Order(self, coffee, price)
        return new_order

    
    @classmethod
    def most_aficionado(cls, coffee):
        """Return the customer who spent the most money on this coffee."""
        customer_totals = {}

        for order in coffee.orders():
            customer_totals[order.customer] = customer_totals.get(order.customer, 0) + order.price

        if not customer_totals:
            return None

        return max(customer_totals, key=customer_totals.get)

