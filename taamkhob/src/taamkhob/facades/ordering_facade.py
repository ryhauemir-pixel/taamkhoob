from menu.factory import  MenuItemFactory
from menu.decorator import ExtraCheese, ExtraSauce, LargeSize
from order.builder import OrderBuilder
from order.templates import OrderTemplate
from payment.zarinpal_adapter import ZarinPalAdapter
from delivery.snappbox_adapter import SnappBoxAdapter
from notification.notifier import BasicNotifier
from notification.decorators import SMSDecorator, EmailDecorator


class OrderingFacade:

    def place_order(self):

        pizza = MenuItemFactory.create_item("pizza")

        pizza = ExtraCheese(pizza)

        pizza = ExtraSauce(pizza)

        pizza = LargeSize(pizza)

        builder = OrderBuilder()

        builder.add_item(pizza)

        order = builder.build()

        order.show_order()

        template = OrderTemplate(order)

        clone = template.clone()

        print("\nOrder Cloned Successfully")

        payment = ZarinPalAdapter()

        print(payment.pay(order.total_price()))

        delivery = SnappBoxAdapter()

        print(delivery.deliver())

        notifier = BasicNotifier()

        notifier = SMSDecorator(notifier)

        notifier = EmailDecorator(notifier)

        notifier.send("Order Registered Successfully")