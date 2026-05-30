from .concrete_items import Pizza, Burger, Salad


class MenuItemFactory:

    @staticmethod
    def create_item(item_type):

        item_type = item_type.lower()

        if item_type == "pizza":
            return Pizza()

        elif item_type == "burger":
            return Burger()

        elif item_type == "salad":
            return Salad()

        else:
            raise ValueError("Invalid Menu Item")