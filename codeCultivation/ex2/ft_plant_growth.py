#!/usr/bin/env python3
class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float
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
    rose = Plant("rose", 25.0, 30, 0.8)
    days = 7
    old_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(1, days + 1):
        rose.grow()
        rose.age()
        print(f"=== Day {day} ===")
        rose.show()
    print(f"Growth this week: {(rose.height - old_height):.1f}cm")
