from .interface import PaymentGateway


class IDPayAPI:

    def idpay_request(self, amount):

        return f"{amount} Paid Using IDPay"


class IDPayAdapter(PaymentGateway):

    def __init__(self):

        self.gateway = IDPayAPI()

    def pay(self, amount):

        return self.gateway.idpay_request(
            amount
        )