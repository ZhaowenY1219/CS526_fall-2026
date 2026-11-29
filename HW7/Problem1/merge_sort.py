
import sys


# ============================================================
# Part 1: Merge Sort
# ============================================================

# Step 4: Merge the Two Sorted Halves

def merge(left, right):

    # Create an empty result list
    result = []

    # Initialize two position indexes
    i = 0
    j = 0

    # Compare the first unprocessed elements
    while i < len(left) and j < len(right):

        # Take the left value first when values are equal
        if left[i] <= right[j]:

            result.append(left[i])
            i += 1

        else:

            result.append(right[j])
            j += 1

    # Append all remaining elements from the left list
    while i < len(left):

        result.append(left[i])
        i += 1

    # Append all remaining elements from the right list
    while j < len(right):

        result.append(right[j])
        j += 1

    return result


# Steps 1-5: Implement Merge Sort

def merge_sort(values):

    # Step 1: Check the base case
    if len(values) <= 1:
        return values

    # Step 2: Divide the list into two halves
    mid = len(values) // 2

    left = values[:mid]
    right = values[mid:]

    # Step 3: Recursively sort both halves
    sorted_left = merge_sort(left)
    sorted_right = merge_sort(right)

    # Step 4: Merge the two sorted halves
    # Step 5: Return the completed sorted list
    return merge(sorted_left, sorted_right)


# ============================================================
# Main Program: Read Input and Print Results
# ============================================================

def main():

    # Read the input filename from the command line
    if len(sys.argv) != 2:

        print(
            "Usage: python3 merge_sort.py <input_file>",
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

    # Print the original input values
    print("Input values:")
    print(values)

    # Apply Merge Sort
    sorted_values = merge_sort(values)

    # Print the sorted values
    print("\nSorted values:")
    print(sorted_values)


if __name__ == "__main__":
    main()
