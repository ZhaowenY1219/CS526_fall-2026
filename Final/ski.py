
import sys
from array import array


# Eight possible movement directions:
# Up, Up-Right, Right, Down-Right,
# Down, Down-Left, Left, Up-Left.
DIRECTIONS = (
    (-1, 0),
    (-1, 1),
    (0, 1),
    (1, 1),
    (1, 0),
    (1, -1),
    (0, -1),
    (-1, -1)
)


# ============================================================
# Step 1: Read the input
# ============================================================

def read_input():
    """
    Read the matrix from either:
    1. A file specified on the command line.
    2. Standard input (stdin).
    """

    if len(sys.argv) > 2:
        raise ValueError("Usage: python3 ski.py [input_file]")

    if len(sys.argv) == 2:
        with open(sys.argv[1], "rb") as input_file:
            tokens = iter(input_file.read().split())
    else:
        tokens = iter(sys.stdin.buffer.read().split())

    try:
        m = int(next(tokens))
        n = int(next(tokens))
    except StopIteration as exc:
        raise ValueError(
            "Input must contain the number of rows and columns."
        ) from exc

    if m <= 0 or n <= 0:
        raise ValueError(
            "The number of rows and columns must be positive."
        )

    # Store all altitude values in one flat array.
    total_cells = m * n
    altitudes = array("q")

    try:
        for _ in range(total_cells):
            altitude = int(next(tokens))

            if altitude < 0:
                raise ValueError(
                    "Altitude values must be non-negative."
                )

            altitudes.append(altitude)

    except StopIteration as exc:
        raise ValueError(
            "Input does not contain enough altitude values."
        ) from exc

    # Check that there are no extra values.
    try:
        next(tokens)
    except StopIteration:
        pass
    else:
        raise ValueError(
            "Input contains more altitude values than expected."
        )

    return m, n, altitudes


# ============================================================
# Step 2 and Step 3: Graph traversal using Iterative DFS
# Generate a topological order
# ============================================================

def get_topological_order(altitudes, m, n):

    total_cells = m * n

    # Cell states:
    # 0 = NOT_STARTED
    # 1 = IN_PROGRESS
    # 2 = DONE
    state = bytearray(total_cells)

    # Store cells in DFS finishing order.
    done = array("q")

    # Explicit stack:
    # stack_cells stores the current cell.
    # stack_next stores the next direction to examine.
    stack_cells = array("q")
    stack_next = array("b")

    # Start DFS from every unvisited cell.
    # Row-major order: left to right, top to bottom.
    for start in range(total_cells):

        if state[start] != 0:
            continue

        # Mark the starting cell IN_PROGRESS.
        state[start] = 1

        # Each stack frame stores:
        # (cell index, next direction index).
        stack_cells.append(start)
        stack_next.append(0)

        while stack_cells:

            current = stack_cells[-1]
            direction_index = stack_next[-1]

            if direction_index < 8:

                # Remember the next direction before
                # exploring a possible neighboring cell.
                stack_next[-1] += 1

                row, col = divmod(current, n)

                dr, dc = DIRECTIONS[direction_index]

                neighbor_row = row + dr
                neighbor_col = col + dc

                # Check matrix boundaries.
                if not (
                    0 <= neighbor_row < m
                    and 0 <= neighbor_col < n
                ):
                    continue

                neighbor = neighbor_row * n + neighbor_col

                # Only follow a legal downhill edge.
                if altitudes[neighbor] >= altitudes[current]:
                    continue

                # Explore a neighbor that has not been visited.
                if state[neighbor] == 0:

                    state[neighbor] = 1

                    stack_cells.append(neighbor)
                    stack_next.append(0)

                # DONE neighbors are skipped because
                # their outgoing edges have already been explored.
                #
                # An IN_PROGRESS neighbor cannot occur here
                # because every directed edge strictly decreases
                # altitude, so the graph contains no directed cycle.

            else:

                # All eight directions have been examined.
                # Backtrack and mark the current cell DONE.

                stack_cells.pop()
                stack_next.pop()

                state[current] = 2
                done.append(current)

    # Reverse the DONE list to obtain topological order.
    done.reverse()

    return done


# ============================================================
# Step 4: Find the maximum altitude
# Step 5: Initialize the Dynamic Programming table
# Step 6: Process cells in topological order and update DP
# Step 7: Find and output the final answer
# ============================================================

def longest_ski_run(altitudes, m, n):

    total_cells = m * n

    # Find the highest altitude in the matrix.
    max_altitude = max(altitudes)

    # Generate the topological order using iterative DFS.
    order = get_topological_order(altitudes, m, n)

    # Initialize the DP table with -1.
    # -1 means the cell has not been reached
    # from any highest-altitude starting cell.
    dp = array("q", [-1]) * total_cells

    # Initialize every highest-altitude cell as a starting point.
    for cell in range(total_cells):

        if altitudes[cell] == max_altitude:
            dp[cell] = 0

    # Process all cells in topological order.
    for current in order:

        # Skip cells that cannot be reached from a starting point.
        if dp[current] == -1:
            continue

        row, col = divmod(current, n)

        current_altitude = altitudes[current]

        # Moving to a neighbor adds one step.
        next_distance = dp[current] + 1

        # Examine all eight possible neighbors.
        for dr, dc in DIRECTIONS:

            neighbor_row = row + dr
            neighbor_col = col + dc

            # Check matrix boundaries.
            if not (
                0 <= neighbor_row < m
                and 0 <= neighbor_col < n
            ):
                continue

            neighbor = neighbor_row * n + neighbor_col

            # Only move to a strictly lower altitude.
            if altitudes[neighbor] < current_altitude:

                # Keep the longest path found so far.
                if next_distance > dp[neighbor]:

                    dp[neighbor] = next_distance

    # The DP values already represent the number of moves.
    answer = max(dp)

    return answer


# ============================================================
# Main Program
# ============================================================

def main():

    try:
        m, n, altitudes = read_input()

        answer = longest_ski_run(altitudes, m, n)

        # The assignment requires a single-line output.
        print(answer)

    except (OSError, ValueError) as error:

        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
