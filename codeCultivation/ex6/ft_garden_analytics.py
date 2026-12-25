class Plant:
    class Stats:
        def __init__(self) -> None:
            self.grow = 0
            self.age = 0
            self.show = 0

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
        self.stats = self.Stats()

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls) -> Self:
        return cls("Unknown", 0.0, 0, 0.0)

    def show(self) -> None:
        self.stats.show += 1
        print(
            f"{self.name.capitalize()}: "
            f"{self._height:.1f}cm, "
            f"{self._days_old} days old"
        )

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print("Error, height can’t be negative\nHeight update rejected")
        else:
            self.height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print("Error, age can’t be negative\nAge update rejected")
        else:
            self.age = new_age
    
    def get_age(self) -> int:
        return self._days_old

    def get_height(self) -> float:
        return self._height

    def grow(self) -> None:
        self.set_height(self._height + self.grow_rate)

    def age(self) -> None:
        self.set_age(self._days_old + 1)

    def show_stats(self) -> None:
        print(f"[statistics for {self.name.capitalize()}]")
        print(f"Stats: {self.stats.grow} grow, {self.stats.age} age, {self.stats.show} show")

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

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if not self.is_blooming:
            print(f"{self.name.capitalize()} has not bloomed yet")
        else:
            print(f"{self.name.capitalize()} is blooming beautifully!")

    def bloom(self) -> None:
        self.is_blooming = True


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.shade = 0

    def __init__(self, name: str, height: float, age: int, grow_rate: float, trunk_diameter: float):
        super().__init__(name, height, age, grow_rate)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")
    
    def produce_shade(self) -> None:
        self.stats.shade += 1
        print(f"[asking the {self.name} to produce shade]\nTree Oak now produces a shade of {self.height}cm long and {self.trunk_diameter}cm wide.")

    def show_stats(self) -> None:
        super().show_stats()
        print(f"{self.stats.shade} shade")

class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, grow_rate: float, color: str, is_blooming: bool, seed_count: int):
        super().__init__(name, height, age, grow_rate, color, is_blooming)
        self.seed_count = 0

    def produce_seeds(self) -> None:
        if self.is_blooming:
            self.seed_count = 20;

    def show(self):
        super().show()
        if not self.is_blooming:
            print(f"{self.name.capitalize()} has not bloomed yet")
            print(f"Seeds: {self.seed_count}")

if __name__ == "__main__":
            print(f"[asking the {self.name} to grow and bloom]")
    rose = Flower("rose", 15.0, 10, 1.533, "red", False)
    oak = Tree("oak", 200.0, 365, 0.4, 5.0)
    sunflower = Seed("sunflower", 80.0, 45, 1, "yellow", False, 0)
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")
    print("\n=== Flower")
    rose.show()
    rose.show_stats()
    rose.bloom()
    rose.show_stats()
    print("\n=== Tree")
    oak.show()
    oak.show_stats()
    oak.produce_shade()
    oak.show_stats()
    print("\n=== Seed")
    sunflower.show()
    sunflower.bloom()
    sunflower.produce_seeds()
    sunflower.show_stats()