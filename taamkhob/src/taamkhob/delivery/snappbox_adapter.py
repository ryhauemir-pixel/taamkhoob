from .interface import DeliveryService


class SnappBoxAPI:

    def send_package(self):

        return "Delivered By SnappBox"


class SnappBoxAdapter(DeliveryService):

    def __init__(self):

        self.delivery = SnappBoxAPI()

    def deliver(self):

        return self.delivery.send_package()