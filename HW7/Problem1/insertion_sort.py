
import sys


# ============================================================
# Part 3: Insertion Sort
# ============================================================

def insertion_sort(a):

    # Step 1: The first element is initially sorted

    # Step 2: Select the next key
    for i in range(1, len(a)):

        key = a[i]

        # Set the comparison index
        j = i - 1

        # Step 3: Compare the key with the sorted portion
        while j >= 0 and a[j] > key:

            # Shift the larger value one position to the right
            a[j + 1] = a[j]

            # Move to the previous element
            j -= 1

        # Step 4: Insert the key into the correct position
        a[j + 1] = key

        # Step 5: Continue with the next key

    return a


# ============================================================
# Main Program: Read Input and Print Results
# ============================================================

def main():

    # Read the input filename from the command line
    if len(sys.argv) != 2:

        print(
            "Usage: python3 insertion_sort.py <input_file>",
            file=sys.stderr
        )
        return

    filename = sys.argv[1]

    try:

        # Read integers from the input file, one per line
        values = []

        with open(filename, "r") as file:

            for line_number, line in enumerate(file, start=1):

                text = line.strip()

                if not text:
                    continue

                try:
                    values.append(int(text))

                except ValueError:
                    raise ValueError(
                        f"Invalid integer on line {line_number}: {text}"
                    )

    except (OSError, ValueError) as error:

        print(f"Error: {error}", file=sys.stderr)
        return

    # Print the original input values before sorting
    print("Input values:")
    print(values)

    # Create a separate list for sorting
    sorted_values = values.copy()

    # Apply Insertion Sort
    insertion_sort(sorted_values)

    # Print the sorted values
    print("\nSorted values:")
    print(sorted_values)


if __name__ == "__main__":
    main()
