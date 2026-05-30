from .item import MenuItem


class MenuItemDecorator(MenuItem):

    def __init__(self, item):

        self.item = item


class ExtraCheese(MenuItemDecorator):

    def get_price(self):

        return self.item.get_price() + 40000

    def get_description(self):

        return (
            self.item.get_description()
            + " + Extra Cheese"
        )


class ExtraSauce(MenuItemDecorator):

    def get_price(self):

        return self.item.get_price() + 20000

    def get_description(self):

        return (
            self.item.get_description()
            + " + Sauce"
        )


class RemoveOnion(MenuItemDecorator):

    def get_price(self):

        return self.item.get_price()

    def get_description(self):

        return (
            self.item.get_description()
            + " Without Onion"
        )


class LargeSize(MenuItemDecorator):

    def get_price(self):

        return self.item.get_price() + 80000

    def get_description(self):

        return (
            self.item.get_description()
            + " Large Size"
        )