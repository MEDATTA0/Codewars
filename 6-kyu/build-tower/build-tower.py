def tower_builder(n_floors: int):
    tower: list[str] = []
    pad = n_floors - 1
    last_floor = "*"
    for i in range(n_floors, 0, -1):
        current_floor = " " * pad + last_floor + " " * pad
        last_floor += "*" * 2
        tower.append(current_floor)
        pad -= 1
​
    return tower
​