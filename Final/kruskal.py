
import sys


# ============================================================
# Union-Find Data Structure
# Supports MAKE-SET, FIND, and UNION operations.
# ============================================================

class UnionFind:

    def __init__(self, n):
        """
        Initialize each site as an independent group.

        parent[i] = i means site i is its own leader.
        size[i] = 1 means each group initially has one site.
        """

        self.parent = list(range(n))
        self.size = [1] * n

    # --------------------------------------------------------
    # FIND: Find the leader (root) of a site's group.
    # Path Compression is used to shorten future searches.
    # --------------------------------------------------------

    def find(self, x):

        # First, find the root of the group.
        root = x

        while self.parent[root] != root:
            root = self.parent[root]

        # Then, make all visited nodes point directly to the root.
        while self.parent[x] != x:
            next_x = self.parent[x]
            self.parent[x] = root
            x = next_x

        return root

    # --------------------------------------------------------
    # UNION: Merge two different groups.
    # Union by Size attaches the smaller group to the larger one.
    # The arguments are the roots returned by FIND.
    # --------------------------------------------------------

    def union(self, root_u, root_v):

        # Attach the smaller group to the larger group.
        if self.size[root_u] < self.size[root_v]:
            root_u, root_v = root_v, root_u

        self.parent[root_v] = root_u
        self.size[root_u] += self.size[root_v]


# ============================================================
# Step 1: Read the input and store the sites and trails.
# ============================================================

def read_input():

    # Accept either a filename or standard input.
    if len(sys.argv) > 2:
        raise ValueError(
            "Usage: python3 kruskal.py [input_file]"
        )

    if len(sys.argv) == 2:

        with open(sys.argv[1], "r", encoding="utf-8") as input_file:
            input_text = input_file.read()

    else:
        input_text = sys.stdin.read()

    lines = input_text.splitlines()

    # Find the first non-empty line containing the site names.
    first_line_index = None

    for i, line in enumerate(lines):

        if line.strip():
            first_line_index = i
            break

    if first_line_index is None:
        raise ValueError("Input does not contain any site names.")

    # Read all site names.
    sites = lines[first_line_index].split()

    if not sites:
        raise ValueError("At least one site is required.")

    if len(set(sites)) != len(sites):
        raise ValueError("Site names must be unique.")

    # Assign a unique index to each site.
    site_index = {
        site: i for i, site in enumerate(sites)
    }

    # Store every trail as a separate record.
    trails = []

    for line in lines[first_line_index + 1:]:

        if not line.strip():
            continue

        parts = line.split()

        if len(parts) != 3:
            raise ValueError(
                f"Invalid trail line: {line}"
            )

        site_u, site_v, cost_text = parts

        # Check that both endpoints exist.
        if site_u not in site_index or site_v not in site_index:
            raise ValueError(
                f"Unknown site in trail: {line}"
            )

        try:
            cost = int(cost_text)

        except ValueError as exc:
            raise ValueError(
                f"Invalid trail cost: {line}"
            ) from exc

        # Preserve the original trail line and endpoint order.
        # Repeated pairs of sites are kept as separate trails.
        trail = {
            "u": site_index[site_u],
            "v": site_index[site_v],
            "cost": cost,
            "original_line": line.strip()
        }

        trails.append(trail)

    return sites, trails


# ============================================================
# Step 2: Sort all trails by cost.
# Python's sorted() is stable, so equal-cost trails
# remain in their original input order.
# ============================================================

def sort_trails(trails):

    sorted_trails = sorted(
        trails,
        key=lambda trail: trail["cost"]
    )

    return sorted_trails


# ============================================================
# Step 3, Step 4, and Step 5:
# Initialize Union-Find, scan the sorted trails,
# detect cycles, and stop after accepting n - 1 trails.
# ============================================================

def kruskal(sites, sorted_trails):

    n = len(sites)

    # A single site needs no trails.
    if n == 1:
        return "Trails to pave:\nTotal cost: 0"

    # Initialize the Union-Find structure.
    union_find = UnionFind(n)

    # Store accepted trails and their total cost.
    accepted_trails = []
    total_cost = 0

    # Examine trails from lowest cost to highest cost.
    for trail in sorted_trails:

        u = trail["u"]
        v = trail["v"]
        cost = trail["cost"]

        # Find the leaders of the two endpoint groups.
        root_u = union_find.find(u)
        root_v = union_find.find(v)

        # The endpoints belong to different groups.
        # Accept the trail because it does not create a cycle.
        if root_u != root_v:

            accepted_trails.append(trail)
            total_cost += cost

            # Merge the two groups using Union by Size.
            union_find.union(root_u, root_v)

            # Stop when all sites are connected.
            if len(accepted_trails) == n - 1:
                break

        # If both roots are the same, reject the trail.
        # Adding it would create a cycle.
        # No changes are needed to the accepted trails or total cost.

    # ========================================================
    # Step 6: Handle disconnected graphs and output the result.
    # ========================================================

    # If fewer than n - 1 trails were accepted,
    # not all sites can be connected.
    if len(accepted_trails) < n - 1:

        return "Cannot connect all sites"

    # Build the required output.
    output_lines = ["Trails to pave:"]

    # Print trails in the order they were accepted.
    # Use the original input line to preserve endpoint order.
    for trail in accepted_trails:

        output_lines.append(
            "  " + trail["original_line"]
        )

    output_lines.append(
        f"Total cost: {total_cost}"
    )

    return "\n".join(output_lines)


# ============================================================
# Main Program
# ============================================================

def main():

    try:

        # Step 1: Read the input.
        sites, trails = read_input()

        # Step 2: Sort trails by cost.
        sorted_trails = sort_trails(trails)

        # Steps 3-6: Run Kruskal's Algorithm.
        result = kruskal(sites, sorted_trails)

        # Print the final result.
        print(result)

    except (OSError, ValueError) as error:

        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
