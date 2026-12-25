#!/usr/bin/env python3

class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float = 1.0
    ) -> None:
        self.name = name
        self.height = height
        self.days_old = age
        self.grow_rate = grow_rate

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, "
            f"{self.days_old} days old"
        )

    def grow(self) -> None:
        self.height += self.grow_rate

    def age(self) -> None:
        self.days_old += 1


if __name__ == "__main__":
    plants = [
        Plant("rose", 25.0, 30),
        Plant("oak", 200.0, 365),
        Plant("cactus", 5.0, 90),
        Plant("sunflower", 80.0, 45),
        Plant("fern", 15.0, 120),
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
