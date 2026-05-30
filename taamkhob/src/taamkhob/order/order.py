class Order:

    def __init__(self):

        self.items = []

    def add_item(self, item):

        self.items.append(item)

    def total_price(self):

        return sum(
            item.get_price()
            for item in self.items
        )

    def show_order(self):

        print("\n===== ORDER =====")

        for item in self.items:

            print(
                f"{item.get_description()} "
                f"=> {item.get_price()}"
            )

        print("------------------")
        print(f"TOTAL: {self.total_price()}")