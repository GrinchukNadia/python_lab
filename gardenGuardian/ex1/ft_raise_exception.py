def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    elif temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")

    for temp_str in ("25", "abc", "100", "-50", "34rfb"):
        try:
            print(f"Input data is ’{temp_str}’")
            num = input_temperature(temp_str)
        except ValueError as error:
            print(
                f"Caught input_temperature error: "
                f"{error}\n"
            )
        else:
            print(f"Temperature is now {num}°C\n")

    print("All tests completed - program didn’t crash!")


if __name__ == "__main__":
    test_temperature()
