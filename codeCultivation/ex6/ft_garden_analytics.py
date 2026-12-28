class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_stats = 0
            self._age_stats = 0
            self._show_stats = 0

        def set_grow_stats(self) -> None:
            self._grow_stats += 1

        def set_age_stats(self) -> None:
            self._age_stats += 1

        def set_show_stats(self) -> None:
            self._show_stats += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_stats} grow, "
                f"{self._age_stats} age, "
                f"{self._show_stats} show"
            )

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
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def show(self) -> None:
        self.stats.set_show_stats()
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
        self.stats.set_grow_stats()
        for _ in range(days):
            self.set_height(self._height + self.grow_rate)

    def age(self, days: int = 1) -> None:
        self.stats.set_age_stats()
        for _ in range(days):
            self.set_age(self._days_old + 1)

    def show_stats(self) -> None:
        self.stats.display()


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


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        grow_rate: float,
        color: str,
        is_blooming: bool = False
    ) -> None:
        super().__init__(name, height, age, grow_rate, color, is_blooming)
        self.seed_count = 0

    def produce_seeds(self, count: int = 0) -> None:
        if self.is_blooming and count > 0:
            self.seed_count = count

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seed_count}")


class Tree(Plant):
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def set_shade_stats(self) -> None:
            self._shade += 1

        def get_shade_stats(self) -> int:
            return self._shade

    stats: Stats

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
        self.stats.set_shade_stats()
        print(
            f"Tree {self.name.capitalize()} "
            f"now produces a shade of {self.get_height():.1f}cm long "
            f"and {self.trunk_diameter:.1f}cm wide.")

    def show_stats(self) -> None:
        super().show_stats()
        print(f"{self.stats.get_shade_stats()} shade")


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


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name.capitalize()}]")
    plant.show_stats()


if __name__ == "__main__":
    rose = Flower("rose", 15.0, 10, 8.0, "red")
    oak = Tree("oak", 200.0, 365, 0.4, 5.0)
    sunflower = Seed("sunflower", 80.0, 45, 1.5, "yellow", False)
    anonymous = Plant.create_anonymous()

    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("\n=== Flower")
    rose.show()
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_statistics(rose)

    print("\n=== Tree")
    oak.show()
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_statistics(oak)

    print("\n=== Seed")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(20)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.produce_seeds(42)
    sunflower.show()
    display_statistics(sunflower)

    print("\n=== Anonymous")
    anonymous.show()
    display_statistics(anonymous)
