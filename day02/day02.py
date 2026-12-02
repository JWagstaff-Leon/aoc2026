def read_instructions_from_file(file_name: str) -> str:
    with open(file_name, "r") as fin:
        instruction_list: str = fin.readline()
    return instruction_list[:-1] # Remove new line


def calculate_value(instruction: str) -> int:
    match instruction:
        case "r":
            return 0
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5
        case _:
            raise Exception(f"calculate_instruction_value - Invalid input: \"{instruction}\"")


def calculate_distance(dest: str, start: str) -> int:
    if start == dest:
        return 6
    return (calculate_value(dest) - calculate_value(start)) % 6


def compute_next_furthest_list(start: str) -> list[str]:
    furthest_order_list: list[str] = []
    default_order: list[str] = ["r", "o", "y", "g", "b", "v"]
    start_index: int = calculate_value(start)

    furthest_order_list.append(default_order[(start_index + 0) % 6])
    furthest_order_list.append(default_order[(start_index + 5) % 6])
    furthest_order_list.append(default_order[(start_index + 4) % 6])
    furthest_order_list.append(default_order[(start_index + 3) % 6])
    furthest_order_list.append(default_order[(start_index + 2) % 6])
    furthest_order_list.append(default_order[(start_index + 1) % 6])

    return furthest_order_list


def part1() -> int:
    distance: int = 0
    current_location = "r"

    instructions: str = read_instructions_from_file("input.txt")
    for instruction in instructions:
        distance += calculate_distance(instruction, current_location)
        current_location = instruction

    return distance


def part2() -> int:
    distance: int = 0
    current_location = "r"

    instructions: str = read_instructions_from_file("input.txt")
    instruction_counts: dict[str, int] = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0
    }
    for instruction in instructions:
        instruction_counts[instruction] += 1

    while True:
        valid_next_furthest_list: list[str] = [next_furthest for next_furthest in compute_next_furthest_list(current_location) if instruction_counts[next_furthest] > 0]
        if len(valid_next_furthest_list) < 1:
            return distance
        next_furthest: str = valid_next_furthest_list[0]
        distance += calculate_distance(next_furthest, current_location)
        current_location = next_furthest
        instruction_counts[next_furthest] -= 1


if __name__ == "__main__":
    print(f"part 1: {part1()}")
    print(f"part 2: {part2()}")
