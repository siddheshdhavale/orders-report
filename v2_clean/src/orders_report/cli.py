import argparse
from .core import load_orders, build_report, top_items


def main() -> None:
    # argparse --> clean ui for reusability
    parser = argparse.ArgumentParser(description="Generate an orders report.")
    parser.add_argument("csv_path", help="Path to orders CSV")
    parser.add_argument("--topn", type=int, default=5, help="How many top items to show")
    args = parser.parse_args()

    orders = load_orders(args.csv_path)
    report = build_report(orders)

    print("REPORT")
    print("======")
    print(f"Total Revenue: {report.total_revenue:.2f}")
    print(f"Orders: {report.order_count}")
    print(f"Average Order Value: {report.average_order_value:.2f}")

    print("\nRevenue by Category:")
    for cat, amt in report.revenue_by_category.items():
        print(f" - {cat}: {amt:.2f}")

    print("\nTop Items by Revenue:")
    for i, (name, amt) in enumerate(top_items(report.revenue_by_item, args.topn), start=1):
        print(f"{i}. {name} => {amt:.2f}")


if __name__ == "__main__":
    main()
