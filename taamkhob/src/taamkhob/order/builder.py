from .order import Order


class OrderBuilder:
   
    def __init__(self):

        self.order = Order()

    def add_item(self, item):

        self.order.add_item(item)

        return self

    def build(self):

        return self.order