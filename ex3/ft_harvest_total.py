def ft_harvest_total() -> None:
    x: str = input("Day 1 harvest: ")
    y: str = input("Day 2 harvest: ")
    z: str = input("Day 3 harvest: ")
    total: int = int(x) + int(y) + int(z)
    print(f"Total harvest: {total}")
