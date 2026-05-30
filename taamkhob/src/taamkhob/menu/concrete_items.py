from .item import MenuItem


class Pizza(MenuItem):

    def get_price(self):
        return 250000

    def get_description(self):
        return "Pizza"


class Burger(MenuItem):

    def get_price(self):
        return 180000

    def get_description(self):
        return "Burger"


class Salad(MenuItem):

    def get_price(self):
        return 120000

    def get_description(self):
        return "Salad"