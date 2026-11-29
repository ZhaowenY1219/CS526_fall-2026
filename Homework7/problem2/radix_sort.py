"""LSD Radix Sort for non-negative integers.

Usage:
    python3 radix_sort.py <input_file>

The input file must contain one non-negative integer per line.
"""

import sys


def radix_sort(numbers):
    """Return the numbers sorted in increasing order using LSD Radix Sort.

    The algorithm uses Base 10 and stable bucket passes, processing digits
    from the ones position to the most significant position.
    """

    # Step 1: Determine the number of digit passes.
    # An empty list needs no passes. The number 0 has one digit.
    current_values = numbers.copy()

    if not current_values:
        return []

    max_value = max(current_values)
    digit_count = len(str(max_value))

    # Step 2: Start at the ones position (k = 0).
    k = 0

    # Step 5: Repeat the bucket passes until every digit position
    # up to the most significant digit has been processed.
    while k < digit_count:

        # Create ten empty buckets for digit values 0 through 9.
        buckets = [[] for _ in range(10)]

        # Step 3: Distribute values into buckets using the current digit.
        # Scan from left to right and append, preserving the order of
        # values that enter the same bucket. This makes the pass stable.
        for value in current_values:
            digit = (value // (10 ** k)) % 10
            buckets[digit].append(value)

        # Step 4: Collect the buckets from 0 through 9.
        # The order inside each bucket is kept unchanged.
        next_values = []

        for bucket in buckets:
            next_values.extend(bucket)

        # Use the collected list as the input to the next digit pass.
        current_values = next_values

        # Move one position to the left: ones, tens, hundreds, ...
        k += 1

    # Step 6: Return the fully sorted list.
    return current_values


def read_input_file(filename):
    """Read one non-negative integer per line from filename."""
    values = []

    with open(filename, "r", encoding="utf-8") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            stripped_line = line.strip()

            # Ignore blank lines, if any.
            if not stripped_line:
                continue

            try:
                value = int(stripped_line)
            except ValueError as error:
                raise ValueError(
                    f"Line {line_number} is not a valid integer: {stripped_line!r}"
                ) from error

            if value < 0:
                raise ValueError(
                    f"Line {line_number} contains a negative integer: {value}"
                )

            values.append(value)

    return values


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 radix_sort.py <input_file>", file=sys.stderr)
        return 1

    filename = sys.argv[1]

    try:
        original_values = read_input_file(filename)
    except OSError as error:
        print(
            f"Error opening or reading file '{filename}': {error}",
            file=sys.stderr
        )
        return 1
    except ValueError as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 1

    sorted_values = radix_sort(original_values)

    # Print the original input first, followed by the sorted output.
    print("Original input:", original_values)
    print("Sorted output:", sorted_values)

    return 0


if __name__ == "__main__":
    sys.exit(main())
