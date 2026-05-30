from .interface import DeliveryService


class InHouseDelivery(DeliveryService):

    def deliver(self):

        return "Delivered By Internal Courier"