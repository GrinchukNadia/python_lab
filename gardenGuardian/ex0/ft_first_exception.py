def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")

    for temp_str in ("25", "abc", "100", "  34", "34rfb"):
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
