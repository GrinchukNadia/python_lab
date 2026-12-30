import math


def get_player_pos() -> tuple[float, float, float]:
    is_valid = False
    coords: tuple[float, float, float]

    while not is_valid:
        str_coords = input(
            "Enter new coordinates as floats in format 'x,y,z': "
        )
        try:
            x, y, z = str_coords.split(",")
            try:
                coords = (
                    float(current := x),
                    float(current := y),
                    float(current := z)
                )
                is_valid = True
            except ValueError as error:
                print(
                    f"Error on parameter '{current}': "
                    f"{error}"
                )
        except ValueError:
            print("Invalid syntax")
    return coords


if __name__ == "__main__":
    print("=== Game Coordinate System ===")

    print("Get a first set of coordinates")
    coords_first = get_player_pos()
    print(f"Got a first tuple: {coords_first}")
    x1, y1, z1 = coords_first
    print(
        f"It includes: X={x1}, Y={y1}, Z={z1}\n"
        f"Distance to center: "
        f"{math.sqrt(x1**2 + y1**2 + z1**2):.4f}"
    )

    print("\nGet a second set of coordinates")
    coords_second = get_player_pos()
    x2, y2, z2 = coords_second
    print(
        f"Distance between the 2 sets of coordinates: "
        f"{math.sqrt((x2 - x1)**2 + (y2 - y1)**2 + (z2 - z1)**2):.4f}"
    )
