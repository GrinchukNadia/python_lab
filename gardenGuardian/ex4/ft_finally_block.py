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


def water_plant(plant_name: str) -> None:
    if plant_name != plant_name.capitalize():
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")
    print(f"Watering {plant_name}: [OK]")


def test_watering_system() -> None:
    try:
        print(
            "Testing valid plants...\n"
            "Opening watering system"
        )
        water_plant("Tomato")
        water_plant("Lettuce")
        water_plant("Carrots")
    except PlantError as error:
        print(
            f"Caught {PlantError.__name__}: "
            f"{error}\n"
            ".. ending tests and returning to main"
        )
        return
    finally:
        print("Closing watering system\n")

    try:
        print(
            "Testing invalid plants...\n"
            "Opening watering system"
        )
        water_plant("Tomato")
        water_plant("lettuce")
        water_plant("Carrots")
    except PlantError as error:
        print(
            f"Caught {PlantError.__name__}: "
            f"{error}\n"
            ".. ending tests and returning to main"
        )
        return
    finally:
        print("Closing watering system\n")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")
    test_watering_system()
    print("Cleanup always happens, even with errors!")
