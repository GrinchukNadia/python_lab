#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, "
            f"{self.age} days old"
        )

rose = Plant("rose", 25.0, 30)
oak = Plant("oak", 200.0, 365)
cactus = Plant("cactus", 5.0, 90)
sunflower = Plant("sunflower", 80.0, 45)
fern = Plant("fern", 15.0, 120)

plants = [rose, oak, cactus, sunflower, fern]

if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()
