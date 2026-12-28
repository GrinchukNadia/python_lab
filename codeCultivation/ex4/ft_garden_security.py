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
                f"Error, height can’t be negative\nHeight update rejected"
            )
        else:
            self._height = new_height

    def set_age(self, new_age: int) -> None:
        if new_age < 0:
            print(
                f"{self.name.capitalize()}: "
                f"Error, age can’t be negative\nAge update rejected"
            )
        else:
            self._days_old = new_age

    def get_age(self) -> int:
        return self._days_old

    def get_height(self) -> float:
        return self._height

    def grow(self) -> None:
        self.set_height(self._height + self.grow_rate)

    def age(self) -> None:
        self.set_age(self._days_old + 1)


if __name__ == "__main__":

    rose = Plant("rose", 15.0, 10)
    print("=== Garden Security System ===\nPlant created: ", end="")
    rose.show()
    rose.set_height(25.0)
    print(f"\nHeight updated: {round(rose.get_height())}cm")
    rose.set_age(30)
    print(f"Age updated: {rose.get_age()} days\n")
    rose.set_height(-25)
    rose.set_age(-30)

    print("\nCurrent state: ", end="")
    rose.show()
