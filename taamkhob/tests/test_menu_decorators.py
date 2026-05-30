from taamkhob.menu.factory import MenuItemFactory
from taamkhob.menu.decorator import ExtraCheese

def test_menu_decorator():

    pizza = MenuItemFactory.create_item("pizza")

    pizza = ExtraCheese(pizza)

    assert pizza.get_price() == 290000