from .interface import DeliveryService


class TapsiAPI:

    def tapsi_send(self):

        return "Delivered By Tapsi Delivery"


class TapsiAdapter(DeliveryService):

    def __init__(self):

        self.delivery = TapsiAPI()

    def deliver(self):

        return self.delivery.tapsi_send()