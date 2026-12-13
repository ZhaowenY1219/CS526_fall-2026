
import sys


# ============================================================
# Max Heap: Implementing the Priority Queue
# ============================================================

class MaxHeap:

    def __init__(self):
        """
        Initialize an empty Max Heap.

        Each entry contains:
            priority: the fixed priority of a crack
            crack_index: the original input position

        The heap is stored in an array-based complete binary tree.
        """

        self.data = []

    # --------------------------------------------------------
    # Compare two entries.
    # Higher priority comes first.
    # For equal priorities, the earlier input position comes first.
    # --------------------------------------------------------

    @staticmethod
    def _higher_priority(entry_a, entry_b):

        priority_a, index_a = entry_a
        priority_b, index_b = entry_b

        if priority_a != priority_b:
            return priority_a > priority_b

        return index_a < index_b

    # --------------------------------------------------------
    # Check whether the Max Heap is empty.
    # --------------------------------------------------------

    def is_empty(self):

        return len(self.data) == 0

    # --------------------------------------------------------
    # Insert: Add a new entry and perform Upheap Bubbling.
    # --------------------------------------------------------

    def insert(self, priority, crack_index):

        # Add the new entry at the end of the heap.
        self.data.append((priority, crack_index))

        # Restore the Max Heap property.
        self._upheap(len(self.data) - 1)

    def _upheap(self, index):

        while index > 0:

            # Find the parent index.
            parent = (index - 1) // 2

            # Stop if the parent already has higher priority.
            if not self._higher_priority(
                self.data[index],
                self.data[parent]
            ):
                break

            # Swap the child with its parent.
            self.data[index], self.data[parent] = (
                self.data[parent],
                self.data[index]
            )

            # Continue moving upward.
            index = parent

    # --------------------------------------------------------
    # Extract-Max: Remove the root and return the highest
    # priority entry. Perform Downheap Bubbling afterward.
    # --------------------------------------------------------

    def extract_max(self):

        if self.is_empty():
            raise IndexError("Cannot extract from an empty Max Heap.")

        # Save the root, which has the maximum priority.
        maximum_entry = self.data[0]

        # Remove the last entry.
        last_entry = self.data.pop()

        # If the heap is not empty, move the last entry to the root.
        if self.data:

            self.data[0] = last_entry

            # Restore the Max Heap property.
            self._downheap(0)

        return maximum_entry

    def _downheap(self, index):

        heap_size = len(self.data)

        while True:

            # Find the left and right child indices.
            left = 2 * index + 1
            right = 2 * index + 2

            # Assume the current entry has the highest priority.
            highest = index

            # Compare with the left child.
            if (
                left < heap_size
                and self._higher_priority(
                    self.data[left],
                    self.data[highest]
                )
            ):
                highest = left

            # Compare with the right child.
            if (
                right < heap_size
                and self._higher_priority(
                    self.data[right],
                    self.data[highest]
                )
            ):
                highest = right

            # Stop if the current position is correct.
            if highest == index:
                break

            # Swap with the higher-priority child.
            self.data[index], self.data[highest] = (
                self.data[highest],
                self.data[index]
            )

            # Continue moving downward.
            index = highest


# ============================================================
# Step 1: Read the input
# ============================================================

def read_nonempty_tokens(stream, description):

    while True:

        line = stream.readline()

        if not line:
            raise ValueError(f"Missing {description}.")

        tokens = line.split()

        if tokens:
            return tokens


def read_single_int(stream, description):

    tokens = read_nonempty_tokens(stream, description)

    if len(tokens) != 1:
        raise ValueError(
            f"{description} must contain exactly one integer."
        )

    try:
        return int(tokens[0])

    except ValueError as error:
        raise ValueError(
            f"{description} must be an integer."
        ) from error


def read_cracks(stream, n):
    """
    Read crack records one at a time.

    The input is already sorted by arrival time,
    so no additional sorting is necessary.
    """

    previous_arrival = -1

    for index in range(n):

        tokens = read_nonempty_tokens(
            stream,
            f"crack record {index + 1}"
        )

        if len(tokens) != 2:
            raise ValueError(
                f"Crack record {index + 1} "
                "must contain exactly two integers."
            )

        try:
            arrival_time = int(tokens[0])
            initial_size = int(tokens[1])

        except ValueError as error:
            raise ValueError(
                f"Crack record {index + 1} must contain integers."
            ) from error

        if arrival_time < 0:
            raise ValueError(
                "Crack arrival times must be non-negative."
            )

        if initial_size <= 0:
            raise ValueError(
                "Crack initial sizes must be positive."
            )

        if arrival_time < previous_arrival:
            raise ValueError(
                "Cracks must be listed in non-decreasing "
                "arrival-time order."
            )

        previous_arrival = arrival_time

        yield arrival_time, initial_size


# ============================================================
# Step 2: Calculate a fixed priority for each crack.
# ============================================================

def calculate_priority(arrival_time, initial_size):

    # Current Size = initial size + (current time - arrival time)
    #
    # Current Size = current time + (initial size - arrival time)
    #
    # Fixed Priority = initial size - arrival time

    return initial_size - arrival_time


# ============================================================
# Step 3: Use Max Heap to manage the unfixed cracks.
# Steps 4-8: Repair cracks and simulate floodwater.
# ============================================================

def simulate_flood(n, threshold, drain, crack_records):

    # Initialize the Max Heap.
    max_heap = MaxHeap()

    # Maintain aggregate information for all unfixed cracks.
    remaining_count = 0
    priority_sum = 0

    # Initialize the simulation.
    current_time = 0
    water = 0
    max_water = 0

    # Read crack records one at a time.
    crack_iterator = iter(crack_records)

    next_crack = next(crack_iterator, None)

    processed_cracks = 0

    # Continue while there are cracks not yet added
    # or cracks still waiting to be repaired.
    while processed_cracks < n or not max_heap.is_empty():

        # ----------------------------------------------------
        # Step 7: Skip time units when no unfixed cracks exist.
        # ----------------------------------------------------

        if max_heap.is_empty() and next_crack is not None:

            next_arrival, _ = next_crack

            if current_time < next_arrival:

                gap = next_arrival - current_time

                # Only drainage changes the water level.
                water = max(
                    0,
                    water - drain * gap
                )

                # Jump directly to the next arrival time.
                current_time = next_arrival

        # ----------------------------------------------------
        # Step 3: Add all cracks arriving at current_time.
        # ----------------------------------------------------

        while (
            next_crack is not None
            and next_crack[0] == current_time
        ):

            arrival_time, initial_size = next_crack

            # Calculate the fixed priority.
            priority = calculate_priority(
                arrival_time,
                initial_size
            )

            # Insert the crack into the Max Heap.
            max_heap.insert(
                priority,
                processed_cracks
            )

            # Update the aggregate information.
            remaining_count += 1
            priority_sum += priority

            processed_cracks += 1

            # Read the next crack record.
            next_crack = next(crack_iterator, None)

        # ----------------------------------------------------
        # Step 4: Repair the crack with the maximum priority.
        # ----------------------------------------------------

        if not max_heap.is_empty():

            repaired_priority, _ = max_heap.extract_max()

            # Remove the repaired crack from the aggregates.
            remaining_count -= 1
            priority_sum -= repaired_priority

        # ----------------------------------------------------
        # Step 5: Calculate the total flow from unfixed cracks.
        #
        # Total Flow = remaining_count * current_time
        #              + priority_sum
        # ----------------------------------------------------

        total_flow = (
            remaining_count * current_time
            + priority_sum
        )

        # ----------------------------------------------------
        # Step 6: Update the floodwater level.
        # ----------------------------------------------------

        water = max(
            0,
            water + total_flow - drain
        )

        # Record the historical maximum water level.
        max_water = max(max_water, water)

        # Check the flood threshold immediately.
        if water >= threshold:

            return (
                f"FLOOD\n"
                f"{current_time}\n"
                f"{water}"
            )

        # Move to the next time unit.
        current_time += 1

    # ========================================================
    # Step 8: All cracks have been repaired without flooding.
    # ========================================================

    return (
        f"SAFE\n"
        f"{max_water}"
    )


# ============================================================
# Main Program
# ============================================================

def process_input(stream):

    # Step 1: Read the simulation parameters.
    n = read_single_int(
        stream,
        "The number of cracks"
    )

    threshold = read_single_int(
        stream,
        "The flood threshold"
    )

    drain = read_single_int(
        stream,
        "The drainage amount"
    )

    # Validate the input parameters.
    if n < 0:
        raise ValueError(
            "The number of cracks must be non-negative."
        )

    if threshold <= 0:
        raise ValueError(
            "The flood threshold must be positive."
        )

    if drain <= 0:
        raise ValueError(
            "The drainage amount must be positive."
        )

    # Read crack records lazily to reduce input memory usage.
    cracks = read_cracks(stream, n)

    # Run the event-driven simulation.
    return simulate_flood(
        n,
        threshold,
        drain,
        cracks
    )


def main():

    # Accept either a filename or redirected standard input.
    if len(sys.argv) > 2:

        print(
            "Usage: python3 flood.py [input_file]",
            file=sys.stderr
        )

        sys.exit(1)

    try:

        if len(sys.argv) == 2:

            with open(sys.argv[1], "rb") as input_file:
                result = process_input(input_file)

        else:

            result = process_input(sys.stdin.buffer)

        print(result)

    except (OSError, ValueError) as error:

        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
