def ft_count_harvest_iterative() -> None:
    x: int = int(input("Days until harvest: "))
    i: int = 1
    for i in range(1, x + 1):
        print(f"Day {i}")
    print("Harvest time!")
