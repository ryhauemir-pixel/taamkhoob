import copy


class OrderTemplate:
   
    def __init__(self, order):

        self.order = order

    def clone(self):

        return copy.deepcopy(self.order)