#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, age: int, grow_rate: float):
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
        self.days_old = self.days_old + 1

rose = Plant("rose", 25.0, 30, 0.8)

if __name__ == "__main__":
    days = 10
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(days):
        rose.grow()
        rose.age()
        print(f"=== Day {day + 1} ===")
        rose.show()
    print(f"Growth this week: {(days * rose.grow_rate):.1f}cm")