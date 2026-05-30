from abc import ABC, abstractmethod


class DeliveryService(ABC):

    @abstractmethod
    def deliver(self):
        pass