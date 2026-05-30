from abc import ABC, abstractmethod


class Button(ABC):

    @abstractmethod
    def render(self):
        pass


class MobileButton(Button):

    def render(self):
        return "Mobile Button Rendered"


class WebButton(Button):

    def render(self):
        return "Web Button Rendered"


class UIFactory(ABC):

    @abstractmethod
    def create_button(self):
        pass


class MobileUIFactory(UIFactory):

    def create_button(self):
        return MobileButton()


class WebUIFactory(UIFactory):

    def create_button(self):
        return WebButton()