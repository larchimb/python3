import sys


def parsing(argv: list[str]) -> bool:

    for data in argv:
        try:
            datas = data.split(':')
            int(datas[1])
            if len(datas) != 2 or not datas[0].isalpha():
                raise ValueError
        except (IndexError, ValueError):
            print("Datas must be: <item1:integer1> <item2:integer2>...")
            return False
    return True


def fill_inventory() -> dict[str, int]:
    inventory: dict[str, int] = dict()
    for data in sys.argv[1:]:
        item, quantity = data.split(":")
        inventory[item] = inventory.get(item, 0) + int(quantity)
    return inventory


def analyse(inventory: dict[str, int]) -> None:
    total = sum(inventory.values())
    print("=== Inventory System Analysis ===\n"
          f"Total items in inventory: {total}\n"
          f"Unique item types: {len(inventory)}\n")
    print("=== Current Inventory ===")
    for item, nb in sorted(inventory.items(),
                           key=lambda x: x[1], reverse=True):
        print(f"{item}: {nb} units ({nb/total*100:.1f}%)")


def statistics(inventory: dict[str, int]) -> None:
    most = max(inventory.items(), key=lambda x: x[1])
    least = min(inventory.items(), key=lambda x: x[1])
    print("\n=== Inventory Statistics ===\n"
          f"Most abundant: {most[0]} ({most[1]} units)\n"
          f"Least abundant: {least[0]} ({least[1]} units)")


def categorize(inventory: dict[str, int]) -> None:
    moderate = dict()
    scarce = dict()
    for item, quantity in inventory.items():
        if quantity < 4:
            scarce.update({item: quantity})
        else:
            moderate.update({item: quantity})
    print("\n=== Item Categories ===\n"
          f"Moderate: {moderate}\n"
          f"Scarce: {scarce}")


def manage(inventory: dict[str, int]) -> None:
    low_volume = []
    for item, quantity in inventory.items():
        if quantity < 2:
            low_volume.append(item)
    print("\n=== Management Suggestions ===\n"
          f"Restosck needed: {low_volume}\n")


def get_properties(inventory: dict[str, int], test: str) -> None:
    print("=== Dictionary Properties Demo ===\n"
          f"Dictionary keys: {inventory.keys()}\n"
          f"Dictionary values: {inventory.values()}")
    result = False
    if inventory.get(test):
        result = True
    print(f"Sample lookup - '{test}' in inventory: {result}")


def main() -> None:
    if len(sys.argv) == 1:
        print("No items in your inventory")
        return
    if not parsing(sys.argv[1:]):
        return
    inventory = fill_inventory()
    analyse(inventory)
    statistics(inventory)
    categorize(inventory)
    manage(inventory)
    test = "sword"
    get_properties(inventory, test)


if __name__ == "__main__":
    main()
