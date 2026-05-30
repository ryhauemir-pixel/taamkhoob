from taamkhob.notification.notifier import BasicNotifier
from taamkhob.notification.decorators import SMSDecorator

def test_notification():

    notifier = BasicNotifier()

    notifier = SMSDecorator(notifier)

    notifier.send("Test Message")