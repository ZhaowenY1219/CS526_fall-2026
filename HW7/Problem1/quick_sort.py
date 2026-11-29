
import sys


# ============================================================
# Part 2: Quick Sort
# Pivot Rule: Last Element
# Partition Method: Lomuto Partition
# ============================================================

# Steps 2-4: Choose Pivot and Partition the Subarray

def partition(a, lo, hi):

    # Step 2: Choose the last element as the pivot
    pivot = a[hi]

    # Initialize the boundary index
    i = lo - 1

    # Scan all elements before the pivot
    for j in range(lo, hi):

        # Step 3: Move values <= pivot into the left region
        if a[j] <= pivot:

            i += 1

            # Swap the current value into the left region
            a[i], a[j] = a[j], a[i]

    # Step 4: Place the pivot in its final position
    a[i + 1], a[hi] = a[hi], a[i + 1]

    # Return the final pivot position
    return i + 1


# Steps 1-6: Implement Quick Sort

def quick_sort(a, lo, hi):

    # Step 1: Check the base case
    if lo < hi:

        # Perform partitioning
        p = partition(a, lo, hi)

        # Step 5: Recursively sort the left subarray
        quick_sort(a, lo, p - 1)

        # Recursively sort the right subarray
        quick_sort(a, p + 1, hi)

    # Step 6: Return after all recursive calls are complete


# ============================================================
# Main Program: Read Input and Print Results
# ============================================================

def main():

    # Read the input filename from the command line
    if len(sys.argv) != 2:

        print(
            "Usage: python3 quick_sort.py <input_file>",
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

    # Apply Quick Sort
    quick_sort(
        sorted_values,
        0,
        len(sorted_values) - 1
    )

    # Print the sorted values
    print("\nSorted values:")
    print(sorted_values)


if __name__ == "__main__":
    main()
