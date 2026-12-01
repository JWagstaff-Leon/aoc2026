def read_id_counts_from_file(file_name: str) -> dict[str, int]:
    ids: dict[str, int] = {}
    with open("input.txt", "r") as fin:
        for id in fin:
            id = id[:-1] # Remove the newline character
            if id not in ids:
                ids[id] = 0
            ids[id] += 1
    return ids


def get_n_highest_counts(counts: dict[str, int], n: int) -> list[str]:
    count_list: list[tuple[str, int]] = []
    for key, count in counts.items():
        count_list.append([key, count])
    count_list = sorted(count_list, key=lambda tuple: tuple[1], reverse=True)
    return [count[0] for count in count_list[:n]]


def get_n_lowest_counts(counts: dict[str, int], n: int) -> list[str]:
    count_list: list[tuple[str, int]] = []
    for key, count in counts.items():
        count_list.append([key, count])
    count_list = sorted(count_list, key=lambda tuple: tuple[1])
    return [count[0] for count in count_list[:n]]


def part1() -> int:
    ids = read_id_counts_from_file("input.txt")
    highest_ids = get_n_highest_counts(ids, 3)
    answer: int = 1
    for id in highest_ids:
        answer *= int(id)
    return answer


def part2() -> int:
    ids = read_id_counts_from_file("input.txt")
    lowest_ids = get_n_lowest_counts(ids, 3)
    answer: int = 1
    for id in lowest_ids:
        answer *= int(id)
    return answer


if __name__ == "__main__":
    print(f"Part 1: {part1()}")
    print(f"Part 2: {part2()}")
