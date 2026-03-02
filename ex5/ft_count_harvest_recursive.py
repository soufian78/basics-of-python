def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    print_days(1, days)
    print("Harvest time!")


def print_days(current, days):
    if current > days:
        return
    print("Day", current)
    print_days(current + 1, days)
