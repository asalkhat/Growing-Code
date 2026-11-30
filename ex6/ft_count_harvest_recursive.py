def ft_count_harvest_recursive():
    x = int(input("Days until harvest: "))

    def count_days(y):
        if y > x:
            return
        elif y <= x:
            print(f"Day {y}")
            count_days(y + 1)

    count_days(1)
    print("Harvest time!")
