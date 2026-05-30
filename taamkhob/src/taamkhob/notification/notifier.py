from abc import ABC, abstractmethod


class Notifier(ABC):

    @abstractmethod
    def send(self, message):
        pass


class BasicNotifier(Notifier):

    def send(self, message):

        print(
            f"Notification: {message}"
        )