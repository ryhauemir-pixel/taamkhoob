from taamkhob.payment.zarinpal_adapter import ZarinPalAdapter


def test_payment():

    payment = ZarinPalAdapter()

    result = payment.pay(1000)

    assert "ZarinPal" in result