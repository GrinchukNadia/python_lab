class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.__height = 0.0
        self.__age = 0

        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        print(
            f"{self.name.capitalize()}: "
            f"{self.__height:.1f}cm, "
            f"{self.__age} days old"
        )

    def set_height(self, new_height: float) -> None:
        if new_height < 0:
            print("Error, height can’t be negative\nHeight update rejected")
        else:
            self.__height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print("Error, age can’t be negative\nAge update rejected")
        else:
            self.__age = new_age


rose = Plant("rose", 15.0, 10)

if __name__ == "__main__":
    print("=== Garden Security System ===\nPlant created: ", end="")
    rose.show()
    rose.set_height(25.0)
    print(f"\nHeight updated: {round(rose.height)}cm")
    rose.set_age(30)
    print(f"Age updated: {rose.age} days\n")
    print(f"{rose.name.capitalize()}: ", end="")
    rose.set_height(-25)
    print(f"{rose.name.capitalize()}: ", end="")
    rose.set_age(-30)
    
    print(f"\nCurrent state: ", end="")
    rose.show()
    