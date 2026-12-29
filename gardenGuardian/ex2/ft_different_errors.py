def garden_operations(operations_number: int) -> None:
    if operations_number == 0:
        raise ValueError

def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")

    for n in (0, 1, 2, 3, 4, 5):
        print(f"Testing operation {n}...")
        try:
            garden_operations(n)
        except Exception as error:
            print(
                f"Caught {type(error)}: "
                f"{error}"
            )

    print("All error types tested successfully!")

if __name__ == "__main__":
    test_error_types()