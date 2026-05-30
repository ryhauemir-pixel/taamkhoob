from abc import ABC, abstractmethod


class MenuItem(ABC):

    @abstractmethod
    def get_price(self):
        pass

    @abstractmethod
    def get_description(self):
        pass