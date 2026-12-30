def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        100/0
    elif operation_number == 2:
        open("/non/existent/file")
    elif operation_number == 3:
        "hello " + 42


def test_error_types() -> None:
    for n in (0, 1, 2, 3, 4, 5):
        print(f"Testing operation {n}...")
        try:
            garden_operations(n)
        except Exception as error:
            print(
                f"Caught {error.__class__.__name__}: "
                f"{error}"
            )
        else:
            print("Operation completed successfully")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("\nAll error types tested successfully!")
