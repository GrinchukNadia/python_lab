import sys

if __name__ == "__main__":
    i = 1
    data = sys.argv
    data_len = len(data)
    print(
        "=== Command Quest ===\n"
        f"Program name: {data[0]}"
    )
    if data_len == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {data_len - 1}")
        while i < data_len:
            print(f"Argument {i}: {data[i]}")
            i += 1

    print(f"Total arguments: {data_len}")
