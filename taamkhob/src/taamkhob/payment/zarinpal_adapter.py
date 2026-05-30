from .interface import PaymentGateway


class ZarinPalAPI:

    def zarinpal_pay(self, amount):

        return f"{amount} Paid Using ZarinPal"


class ZarinPalAdapter(PaymentGateway):

    def __init__(self):

        self.gateway = ZarinPalAPI()

    def pay(self, amount):

        return self.gateway.zarinpal_pay(
            amount
        )