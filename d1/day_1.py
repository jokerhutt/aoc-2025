INPUT_PATH = "/d1/input.txt"
EXAMPLE_PATH = "d1/example.txt"


def load_input(
    submission_path=INPUT_PATH,
    example_path=EXAMPLE_PATH,
    submission: bool = False,
) -> list[str]:
    path = submission_path if submission else example_path
    with open(path) as f:
        return [line.strip() for line in f]


input_data: list[str] = load_input(submission=True)


def split_instruction(instruction: str) -> tuple[str, int]:
    direction: str = instruction[0]
    amount: int = int(instruction[1:])
    return direction, amount


def wrap_number(current: int, to_increment: int) -> int:
    return (current + to_increment) % 100


def crack_password_part1(input_data: list[str], start: int) -> int:
    current: int = start
    count: int = 0

    for step in input_data:
        direction, amount = split_instruction(step)

        if direction == "L":
            amount = -amount

        current = wrap_number(current, amount)

        if current == 0:
            count += 1

    return count


def crack_password_part2(input_data: list[str], start: int) -> int:
    current = start
    count = 0

    for step in input_data:
        direction, amount = split_instruction(step)

        step_dir = -1 if direction == "L" else 1

        for _ in range(amount):
            current = (current + step_dir) % 100
            if current == 0:
                count += 1

    return count


print(f"solution to part 1: {crack_password_part1(input_data, 50)}")
print(f"solution to part 2: {crack_password_part2(input_data, 50)}")
