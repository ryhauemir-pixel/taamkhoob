from .notifier import Notifier


class NotifierDecorator(Notifier):

    def __init__(self, notifier):

        self.notifier = notifier


class SMSDecorator(NotifierDecorator):

    def send(self, message):

        self.notifier.send(message)

        print(
            f"SMS Sent: {message}"
        )


class EmailDecorator(NotifierDecorator):

    def send(self, message):

        self.notifier.send(message)

        print(
            f"Email Sent: {message}"
        )


class PushDecorator(NotifierDecorator):

    def send(self, message):

        self.notifier.send(message)

        print(
            f"Push Notification: {message}"
        )


class PanelDecorator(NotifierDecorator):

    def send(self, message):

        self.notifier.send(message)

        print(
            f"Panel Notification: {message}"
        )