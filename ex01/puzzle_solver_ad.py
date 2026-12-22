import sys
import random


GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def print_puzzle(puzzle):
    for i in range(0, 9, 3):
        print(*puzzle[i:i + 3])


def is_solvable(puzzle):
    numbers = []

    for x in puzzle:
        if x != 0:
            numbers.append(x)

    inversions = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] > numbers[j]:
                inversions += 1

    return inversions % 2 == 0


def generate_random_puzzle():
    puzzle = list(range(9))

    while True:
        random.shuffle(puzzle)

        if is_solvable(puzzle):
            return tuple(puzzle)


def get_neighbors(puzzle):
    neighbors = []

    zero_index = puzzle.index(0)

    row = zero_index // 3
    col = zero_index % 3

    if row > 0:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index - 3]
        new_puzzle[zero_index - 3] = temp

        neighbors.append(tuple(new_puzzle))

    if row < 2:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index + 3]
        new_puzzle[zero_index + 3] = temp

        neighbors.append(tuple(new_puzzle))

    if col > 0:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index - 1]
        new_puzzle[zero_index - 1] = temp

        neighbors.append(tuple(new_puzzle))

    if col < 2:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index + 1]
        new_puzzle[zero_index + 1] = temp

        neighbors.append(tuple(new_puzzle))

    return neighbors


def manhattan(puzzle):
    distance = 0

    for i in range(9):
        number = puzzle[i]

        if number != 0:
            goal_index = number - 1

            current_row = i // 3
            current_col = i % 3

            goal_row = goal_index // 3
            goal_col = goal_index % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


def search(current, path, best_moves, best_path):
    moves = len(path) - 1

    if moves + manhattan(current) >= best_moves[0]:
        return

    if current == GOAL:
        best_moves[0] = moves

        best_path.clear()
        best_path.extend(path)

        print("Solving in", moves, "moves")

        return

    for neighbor in get_neighbors(current):
        if neighbor not in path:
            path.append(neighbor)

            search(neighbor, path, best_moves, best_path)

            path.pop()


def solve_puzzle(start):
    best_moves = [32]
    best_path = []

    path = [start]

    search(start, path, best_moves, best_path)

    return best_path


if len(sys.argv) == 1:
    start = generate_random_puzzle()

elif len(sys.argv) == 10:
    try:
        numbers = []

        for i in range(1, 10):
            number = int(sys.argv[i])
            numbers.append(number)

        if sorted(numbers) == list(range(9)):
            start = tuple(numbers)

        else:
            print("Invalid puzzle! Use numbers from 0 to 8.")
            sys.exit(1)

    except ValueError:
        print("Invalid input! Please enter numbers only.")
        sys.exit(1)

else:
    print("Usage: python3 puzzle_solver_ad.py [9 numbers]")
    sys.exit(1)


print("Initial state of the puzzle:")
print_puzzle(start)

print()
print("Solving the puzzle...")


if not is_solvable(start):
    print("Puzzle is unsolvable!")

else:
    shortest_path = solve_puzzle(start)

    if shortest_path:
        print()
        print("Shortest path found:",
              len(shortest_path) - 1, "moves")

        for i in range(1, len(shortest_path)):
            print()
            print("Step", i, ":")
            print_puzzle(shortest_path[i])

    else:
        print("No solution found!")
