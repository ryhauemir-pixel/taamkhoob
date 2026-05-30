from taamkhob.order.builder import OrderBuilder
from taamkhob.menu.factory import MenuItemFactory

def test_builder():

    pizza = MenuItemFactory.create_item("pizza")

    builder = OrderBuilder()

    order = builder.add_item(pizza).build()

    assert order.total_price() == 250000