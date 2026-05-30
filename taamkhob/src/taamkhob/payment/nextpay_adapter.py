from .interface import PaymentGateway


class NextPayAPI:

    def nextpay_payment(self, amount):

        return f"{amount} Paid Using NextPay"


class NextPayAdapter(PaymentGateway):

    def __init__(self):

        self.gateway = NextPayAPI()

    def pay(self, amount):

        return self.gateway.nextpay_payment(
            amount
        )