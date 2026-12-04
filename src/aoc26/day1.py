# --- Day 1: Dusty Shed ---


def dusty_shed(file_path, reverse):
    with open(file_path) as file:
        counts = {}

        for line in file:
            identifier = int(line)
            counts[identifier] = counts.get(identifier, 0) + 1

    sorted_counts = sorted(
        counts.items(),
        key=lambda x: x[1],
        reverse=reverse,
    )

    multiplier = 1

    for identifier, _ in sorted_counts[:3]:
        multiplier *= identifier

    return multiplier


def part1(file_path):
    return dusty_shed(file_path, True)


def part2(file_path):
    return dusty_shed(file_path, False)
