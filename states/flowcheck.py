"""Integer certificate for the reflected column differences in both directions."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tails"))
from gapcheck import bounds, correction, digit, possible_counts


def vertical_digit(a, b, side, delta):
    lengths = [1 + (bounds(b-i, 2) if b >= i else -1-bounds(i-b, 2))
               - int(b == i and side < 0) for i in range(4)]
    counts = possible_counts(a, b)
    counts[0] += delta
    correction(counts, lengths, b)
    return int(counts[0] == min(counts))


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    for side in (1, -1):
        for axis in ("horizontal", "vertical"):
            def change(a, b):
                if axis == "horizontal":
                    return digit(a, b, -side) - digit(a, b, 0)
                return (vertical_digit(a, b, -side, -side)
                        - vertical_digit(a, b, side, 0))
            rows = [sum(change(a, b) << (7-a) for a in range(8))
                    for b in range(5)]
            assert rows == ([0,-3,63,24,119] if side > 0 else [0,128,-192,-64,-128])
            numerator = sum(3**(4-b) * value for b, value in enumerate(rows))
            denominator = 2**7 * 3**4
            assert 2 * numerator > 3 * 3**4 + 2**8 + denominator // 16
            print(axis, side, rows, numerator, denominator, "gap > 1/32")


if __name__ == "__main__":
    main()
