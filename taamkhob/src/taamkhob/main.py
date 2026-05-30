from facades.ordering_facade import OrderingFacade
from facades.kitchen_facade import KitchenFacade
from facades.reporting_facade import ReportingFacade


def main():

    print("===== TAAMKHOB =====")

    ordering = OrderingFacade()
    ordering.place_order()

    kitchen = KitchenFacade()
    kitchen.prepare_food()

    report = ReportingFacade()
    report.generate_daily_report()


if __name__ == "__main__":
    main()