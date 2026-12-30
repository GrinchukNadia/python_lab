import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    data = []
    i = 1
    while i < len(sys.argv):
        try:
            data.append(int(sys.argv[i]))
        except ValueError:
            print(f"Invalid parameter: '{sys.argv[i]}'")
        i += 1

    if len(data) == 0:
        print(
            f"No scores provided. "
            f"Usage: python3 {sys.argv[0]} <score1> <score2> ..."
        )
    else:

        data_len = len(data)
        print(
            f"Scores processed: {data}\n"
            f"Total players: {data_len}\n"
            f"Total score: {sum(data)}\n"
            f"Average score: {(sum(data) / data_len):.1f}\n"
            f"High score: {max(data)}\n"
            f"Low score: {min(data)}\n"
            f"Score range: {max(data) - min(data)}\n"
        )
