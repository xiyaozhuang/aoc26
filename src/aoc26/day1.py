# --- Day 1: Dusty Shed ---


def part1(file_path):
    with open(file_path) as file:
        counts = {}

        for line in file:
            identifier = int(line)
            counts[identifier] = counts.get(identifier, 0) + 1

    sorted_counts = sorted(
        counts.items(),
        key=lambda x: x[1],
        reverse=True,
    )

    multiplier = 1

    for identifier, _ in sorted_counts[:3]:
        multiplier *= identifier

    return multiplier
