import sys
from stats import average_by_city, read_valid, warmest_city


def main() -> None:
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    best = warmest_city(records)
    print(len(records))
    print(0)
    print(f"{average_by_city(records)[best]:.1f}" if best else "0.0")


if __name__ == "__main__":
    main()
