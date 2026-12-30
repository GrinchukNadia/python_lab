class GardenError(Exception):
    def __init__(
        self,
        error_message: str = "Unknown garden error"
    ) -> None:
        self.args = (error_message,)


class PlantError(GardenError):
    def __init__(
        self,
        error_message: str = "Unknown plant error"
    ) -> None:
        self.args = (error_message,)


class WaterError(GardenError):
    def __init__(
        self,
        error_message: str = "Unknown water error"
    ) -> None:
        self.args = (error_message,)


def check_plant(is_wilting: bool, plant_name: str) -> None:
    if is_wilting:
        raise PlantError(f"The {plant_name} plant is wilting!")


def check_water(water_in_tank: int) -> None:
    if water_in_tank < 100:
        raise WaterError("Not enough water in the tank!")


def test_garden_errors() -> None:
    print("Testing PlantError...")
    try:
        check_plant(True, "tomato")
    except PlantError as error:
        print(
            f"Caught {PlantError.__name__}: "
            f"{error}\n"
        )

    print("Testing WaterError...")
    try:
        check_water(20)
    except WaterError as error:
        print(
            f"Caught {WaterError.__name__}: "
            f"{error}\n"
        )

    print("Testing catching all garden errors...")
    try:
        check_plant(True, "tomato")
    except GardenError as error:
        print(
            f"Caught {GardenError.__name__}: "
            f"{error}"
        )

    try:
        check_water(20)
    except GardenError as error:
        print(
            f"Caught {GardenError.__name__}: "
            f"{error}"
        )


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===\n")
    test_garden_errors()
    print("\nAll custom error types work correctly!")
