
import sys
import random
from collections import deque


GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Print the puzzle
def print_puzzle(puzzle):
    for i in range(0, 9, 3):
        print(*puzzle[i:i + 3])


# Check if the puzzle is solvable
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


# Generate a random puzzle
def generate_random_puzzle():
    puzzle = list(range(9))

    while True:
        random.shuffle(puzzle)

        if is_solvable(puzzle):
            return tuple(puzzle)


# Get all possible moves
def get_neighbors(puzzle):
    neighbors = []

    zero_index = puzzle.index(0)

    row = zero_index // 3
    col = zero_index % 3

    # Move Up
    if row > 0:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index - 3]
        new_puzzle[zero_index - 3] = temp

        neighbors.append(tuple(new_puzzle))

    # Move Down
    if row < 2:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index + 3]
        new_puzzle[zero_index + 3] = temp

        neighbors.append(tuple(new_puzzle))

    # Move Left
    if col > 0:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index - 1]
        new_puzzle[zero_index - 1] = temp

        neighbors.append(tuple(new_puzzle))

    # Move Right
    if col < 2:
        new_puzzle = list(puzzle)

        temp = new_puzzle[zero_index]
        new_puzzle[zero_index] = new_puzzle[zero_index + 1]
        new_puzzle[zero_index + 1] = temp

        neighbors.append(tuple(new_puzzle))

    return neighbors


# Solve the puzzle using BFS
def solve_puzzle(start):
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while len(queue) > 0:

        current = queue.popleft()

        if current == GOAL:
            break

        neighbors = get_neighbors(current)

        for neighbor in neighbors:

            if neighbor in visited:
                continue

            visited.add(neighbor)
            parent[neighbor] = current
            queue.append(neighbor)

    if GOAL in parent:

        path = []
        current = GOAL

        while current != start:
            path.append(current)
            current = parent[current]

        path.reverse()

        return path

    else:
        return None


# Main program

# Step 1: Get the starting puzzle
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
    print("Usage: python3 puzzle_solver.py [9 numbers]")
    sys.exit(1)


# Step 2: Print the starting puzzle
print("Initial state of the puzzle:")
print_puzzle(start)
print("")

print("Solving the puzzle...")


# Step 3: Check if the puzzle can be solved
if is_solvable(start):

    # Step 4: Solve the puzzle
    solution = solve_puzzle(start)

    # Step 5: Print the result
    if solution is None:
        print("Puzzle is unsolvable!")

    elif len(solution) == 0:
        print("Puzzle is already solved!")
        print("Solution found in 0 steps.")

    else:
        print(f"Solution found in {len(solution)} steps.")
        print("")

        for i in range(len(solution)):
            print(f"Step {i + 1}:")
            print_puzzle(solution[i])
            print("")

else:
    print("Puzzle is unsolvable!")
