"""Men-proposing Gale-Shapley algorithm for stable matching.

Usage:
    python3 stable_matching.py <input_file>
"""

import sys


def read_input_file(filename):
    """Read and validate a stable-matching input file."""

    with open(filename, "r", encoding="utf-8") as input_file:
        # Ignore blank lines.
        original_lines = [line.strip() for line in input_file if line.strip()]

    if not original_lines:
        raise ValueError("the file is empty or contains only blank lines")

    # Read n from the first non-blank line.
    try:
        n = int(original_lines[0])
    except ValueError as error:
        raise ValueError(
            "the first non-blank line must be a positive integer n"
        ) from error

    if n <= 0:
        raise ValueError("n must be a positive integer")

    # There must be exactly n lines for men and n lines for women.
    expected_line_count = 1 + 2 * n

    if len(original_lines) != expected_line_count:
        actual_person_lines = len(original_lines) - 1
        raise ValueError(
            f"expected exactly {2 * n} person lines after n, "
            f"but found {actual_person_lines}"
        )

    men_lines = original_lines[1:1 + n]
    women_lines = original_lines[1 + n:]

    men = []
    men_preferences = {}

    women = []
    women_preferences = {}

    # Read the men's names and preference lists.
    for line_number, line in enumerate(men_lines, start=2):
        parts = line.split()

        if len(parts) != n + 1:
            raise ValueError(
                f"line {line_number}: a man's line must contain "
                f"his name followed by exactly {n} women's names"
            )

        man = parts[0]
        preferences = parts[1:]

        men.append(man)
        men_preferences[man] = preferences

    # Read the women's names and preference lists.
    for line_number, line in enumerate(women_lines, start=2 + n):
        parts = line.split()

        if len(parts) != n + 1:
            raise ValueError(
                f"line {line_number}: a woman's line must contain "
                f"her name followed by exactly {n} men's names"
            )

        woman = parts[0]
        preferences = parts[1:]

        women.append(woman)
        women_preferences[woman] = preferences

    # Every person's name must be unique across both groups.
    all_people = men + women

    if len(set(all_people)) != 2 * n:
        seen = set()
        duplicate_name = None

        for name in all_people:
            if name in seen:
                duplicate_name = name
                break
            seen.add(name)

        raise ValueError(
            f"the person name '{duplicate_name}' appears more than once"
        )

    men_set = set(men)
    women_set = set(women)

    # Each man's list must contain every woman exactly once.
    for man in men:
        preferences = men_preferences[man]

        if len(set(preferences)) != n:
            raise ValueError(
                f"{man}'s preference list contains a repeated woman's name"
            )

        if set(preferences) != women_set:
            raise ValueError(
                f"{man}'s preference list must contain every woman exactly once"
            )

    # Each woman's list must contain every man exactly once.
    women_rank = {}

    for woman in women:
        preferences = women_preferences[woman]

        if len(set(preferences)) != n:
            raise ValueError(
                f"{woman}'s preference list contains a repeated man's name"
            )

        if set(preferences) != men_set:
            raise ValueError(
                f"{woman}'s preference list must contain every man exactly once"
            )

        # A smaller position means a higher preference.
        women_rank[woman] = {
            man: position
            for position, man in enumerate(preferences)
        }

    return (
        original_lines,
        men,
        women,
        men_preferences,
        women_rank
    )


def gale_shapley(men, women, men_preferences, women_rank):
    """Return a men-proposing Gale-Shapley matching."""

    # Step 1: Initialize the matching.
    # None means that the person is currently unmatched.
    man_partner = {man: None for man in men}
    woman_partner = {woman: None for woman in women}

    # Store the next position each man should propose to.
    next_proposal = {man: 0 for man in men}

    # Use a Python list as a stack of unmatched men.
    free_men = men.copy()

    # Steps 2-5: Continue while there is an unmatched man who can propose.
    while free_men:

        # Step 2: Select an unmatched man and his next unproposed woman.
        man = free_men.pop()
        position = next_proposal[man]

        # With complete preference lists and equal group sizes,
        # a valid instance produces a perfect matching.
        if position >= len(men_preferences[man]):
            continue

        woman = men_preferences[man][position]

        # Move to the next position so he never proposes twice.
        next_proposal[man] += 1

        current_man = woman_partner[woman]

        # Step 3: An unmatched woman accepts the proposal.
        if current_man is None:
            man_partner[man] = woman
            woman_partner[woman] = man

        # Step 4: A matched woman compares the new man
        # with her current partner.
        elif women_rank[woman][man] < women_rank[woman][current_man]:

            # She prefers the new man: she trades up.
            man_partner[man] = woman
            woman_partner[woman] = man

            # Her previous partner becomes unmatched.
            man_partner[current_man] = None
            free_men.append(current_man)

        else:
            # She rejects the new man.
            # He remains unmatched and can propose again.
            free_men.append(man)

    # Check that the result is a perfect matching.
    if any(partner is None for partner in man_partner.values()):
        raise ValueError(
            "the algorithm could not produce a complete matching"
        )

    return woman_partner


def main():

    if len(sys.argv) != 2:
        print(
            "Usage: python3 stable_matching.py <input_file>",
            file=sys.stderr
        )
        return 1

    filename = sys.argv[1]

    try:
        (
            original_lines,
            men,
            women,
            men_preferences,
            women_rank
        ) = read_input_file(filename)

        # Run the men-proposing Gale-Shapley algorithm.
        woman_partner = gale_shapley(
            men,
            women,
            men_preferences,
            women_rank
        )

    except OSError as error:
        print(f"Invalid input: cannot open or read '{filename}': {error}")
        return 1

    except ValueError as error:
        print(f"Invalid input: {error}")
        return 1

    # Step 6: Print the original input, then the final matching.
    print("Original input:")

    for line in original_lines:
        print(line)

    print("\nFinal matching:")

    # Print couples in the same order that women appear in the input file.
    for woman in women:
        man = woman_partner[woman]
        print(f"{man} {woman}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
