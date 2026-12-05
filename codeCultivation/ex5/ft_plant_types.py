class Plant:
    def __init__(self, name: str, height: float, age: int, grow_rate: float):
        self.name = name
        self.height = height
        self.days_old = age
        self.grow_rate = grow_rate

        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.height:.1f}cm, "
            f"{self.age} days old"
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


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, grow_rate: float, color: str, is_blooming: boolean):
        super().__init__(name, height, age, grow_rate)
        self.color = color
        self.is_blooming = False

    def show(self):
        super().show()
        print(f"Color: {self.color}")

    def bloom(self) -> None:
        if(not self.is_blooming):
            print(f"{self.name.capitalize()} has not bloomed yet")
            print("[asking the rose to bloom]")
            self.is_blooming = True
        self.show()
        print("Rose is blooming beautifully!")

class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, grow_rate: float, trunk_diameter: float):
        super().__init__(name, height, age, grow_rate)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter:.1f}cm")
    
    def produce_shade(self) -> None:
        print(f"[asking the oak to produce shade]\nTree Oak now produces a shade of {self.height}cm long and {self.trunk_diameter}cm wide.")



class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, grow_rate: float, harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age, grow_rate)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}\nNutritional value: {self.nutritional_value}")

    def grow(self, days):
        print(f"[make tomato grow and age for {days} days]")
        self.age += days
        self.nutritional_value = days
        self.height += self.grow_rate
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

if __name__ == "__main__":
    rose = Flower("rose", 15.0, 10, 1.2, "red", False)
    oak = Tree("oak", 200.0, 365, 0.4, 5.0)
    tomato = Vegetable("tomato", 5.0, 10, 42.0, "April", 0)
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose.show()
    rose.bloom()
    print("\n=== Tree")
    oak.show()
    oak.produce_shade()
    print("\n=== Vegetable")
    tomato.show()
    tomato.grow(20)