def recursive_print(days: int) -> None:
    if days > 1:
        recursive_print(days - 1)
    if days != 0:
        print("Day", days)


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    recursive_print(days)
    print("Harvest time!")
