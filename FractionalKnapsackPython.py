class Item:
    def __init__(self, weight, profit):
        self.weight = weight
        self.profit = profit
        self.ratio = profit / weight


def fractional_knapsack(items, capacity):
    items.sort(key=lambda x: x.ratio, reverse=True)

    total_profit = 0.0
    remaining_capacity = capacity

    print("\nSelected Parcels (Fractional Knapsack):")
    for item in items:
        if remaining_capacity == 0:
            break

        if item.weight <= remaining_capacity:
            remaining_capacity -= item.weight
            total_profit += item.profit
            print(f"Full parcel taken (Weight: {item.weight}, Profit: {item.profit})")
        else:
            fraction = remaining_capacity / item.weight
            total_profit += item.profit * fraction
            print(f"Partial parcel taken (Weight: {remaining_capacity}, Profit: {item.profit * fraction:.2f})")
            remaining_capacity = 0

    print(f"\nMaximum Profit: {total_profit:.2f}")


# ---------------------- MAIN PROGRAM ----------------------
if __name__ == "__main__":
    n = int(input("Enter number of parcels: "))
    items = []

    for i in range(n):
        profit = float(input(f"Enter profit for parcel {i + 1}: "))
        weight = float(input(f"Enter weight for parcel {i + 1}: "))
        items.append(Item(weight, profit))

    capacity = float(input("\nEnter maximum truck weight capacity: "))
    fractional_knapsack(items, capacity)
