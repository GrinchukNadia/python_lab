class Plant:
    def __init__(
        self,
        name: str,
        height: float = 0.0,
        age: int = 0,
        grow_rate: float = 1.0
    ) -> None:
        self.name = name
        self._height = 0.0
        self._days_old = 0
        self.grow_rate = grow_rate

        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self._height:.1f}cm, "
            f"{self._days_old} days old"
        )

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print(
                f"{self.name.capitalize()}: "
                f"Error, height can’t be negative\nHeight update rejected")
        else:
            self._height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(
                f"{self.name.capitalize()}: "
                f"Error, age can’t be negative\nAge update rejected")
        else:
            self._days_old = new_age

    def get_age(self) -> int:
        return self._days_old

    def get_height(self) -> float:
        return self._height

    def grow(self, days: int = 1) -> None:
        for _ in range(days):
            self.set_height(self._height + self.grow_rate)

    def age(self, days: int = 1) -> None:
        for _ in range(days):
            self.set_age(self._days_old + 1)


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float,
        color: str,
        is_blooming: bool = False
    ) -> None:
        super().__init__(name, height, age, grow_rate)
        self.color = color
        self.is_blooming = is_blooming

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if not self.is_blooming:
            print(f"{self.name.capitalize()} has not bloomed yet")
        else:
            print(f"{self.name.capitalize()} is blooming beautifully!")

    def bloom(self) -> None:
        self.is_blooming = True


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age, grow_rate)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self.name.capitalize()} "
            f"now produces a shade of {self.get_height():.1f}cm long "
            f"and {self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float,
        harvest_season: str,
        nutritional_value: float
    ) -> None:
        super().__init__(name, height, age, grow_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(
            f"Harvest season: {self.harvest_season.capitalize()}\n"
            f"Nutritional value: {self.nutritional_value:g}"
        )

    def age(self, days: int = 1) -> None:
        super().age(days)
        for _ in range(days):
            self.nutritional_value += 0.5

    def grow(self, days: int = 1) -> None:
        super().grow(days)
        for _ in range(days):
            self.nutritional_value += 0.5


if __name__ == "__main__":
    rose = Flower("rose", 15.0, 10, 1.2, "red", False)
    oak = Tree("oak", 200.0, 365, 0.4, 5.0)
    tomato = Vegetable("tomato", 5.0, 10, 2.1, "April", 0)
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak.show()
    print(f"[asking the {oak.name} to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.age(20)
    tomato.grow(20)
    tomato.show()
