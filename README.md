# Water Sort Puzzle Solver

A Python implementation of a solver for the Water Sort Puzzle game. The goal is to sort colored water in tubes so that each tube contains only one color (or is empty).

## How the Game Works

The Water Sort Puzzle consists of several tubes filled with colored water. Each tube can hold up to 4 units of water. The objective is to sort the colors so that each tube contains only one color (or is completely empty).

### Rules:
1. You can pour water from one tube to another
2. You can only pour water to a tube with the same top color or an empty tube
3. You can only pour the top color of the source tube
4. You cannot pour from an empty tube or to a full tube
5. The goal is achieved when each tube contains only one color (or is empty)

## Features

- **BFS Solver**: Uses Breadth-First Search to find the optimal solution
- **State Validation**: Ensures all moves follow the game rules
- **Visual Output**: Displays the solution step-by-step
- **Flexible Input**: Accepts any valid initial state configuration

## Usage

### Basic Usage

```python
from water_sort_puzzle import solve_water_sort_puzzle

# Define the initial state
initial_state = [
    ['R', 'B', 'R', 'B'],  # Tube 0
    ['B', 'R', 'B', 'R'],  # Tube 1
    [],                    # Tube 2 (empty)
    []                     # Tube 3 (empty)
]

# Solve the puzzle
solution = solve_water_sort_puzzle(initial_state)

if solution:
    print(f"Solution found in {len(solution)} moves!")
else:
    print("No solution exists!")
```

### Using the WaterSortPuzzle Class

```python
from water_sort_puzzle import WaterSortPuzzle

# Create a puzzle instance
puzzle = WaterSortPuzzle(initial_state)

# Solve the puzzle
solution = puzzle.solve()

# Print the solution
puzzle.print_solution()
```

## Input Format

The initial state is represented as a list of tubes, where each tube is a list of colors from bottom to top:

```python
initial_state = [
    ['R', 'G', 'B', 'Y'],  # Tube 0: Red at bottom, Yellow at top
    ['B', 'R', 'G', 'Y'],  # Tube 1: Blue at bottom, Yellow at top
    [],                    # Tube 2: Empty tube
    ['R', 'B', 'G', 'Y']   # Tube 3: Mixed colors
]
```

### Color Representation

You can use any string to represent colors. Common examples:
- Single letters: `'R'`, `'G'`, `'B'`, `'Y'` (Red, Green, Blue, Yellow)
- Full names: `'Red'`, `'Green'`, `'Blue'`, `'Yellow'`
- Numbers: `'1'`, `'2'`, `'3'`, `'4'`

## Output Format

The solver returns a list of moves, where each move is a tuple `(from_tube, to_tube)`:

```python
solution = [(0, 2), (1, 0), (2, 1), ...]
```

This means:
- Move 1: Pour from tube 0 to tube 2
- Move 2: Pour from tube 1 to tube 0
- Move 3: Pour from tube 2 to tube 1
- etc.

## Examples

### Example 1: Simple 2x2 Puzzle

```python
initial_state = [
    ['R', 'B', 'R', 'B'],  # Tube 0
    ['B', 'R', 'B', 'R'],  # Tube 1
    [],                    # Tube 2 (empty)
    []                     # Tube 3 (empty)
]
```

This puzzle can be solved by sorting the red and blue colors into separate tubes.

### Example 2: 4-Color Puzzle

```python
initial_state = [
    ['R', 'G', 'B', 'Y'],  # Tube 0
    ['R', 'G', 'B', 'Y'],  # Tube 1
    ['R', 'G', 'B', 'Y'],  # Tube 2
    ['R', 'G', 'B', 'Y'],  # Tube 3
    [],                    # Tube 4 (empty)
    []                     # Tube 5 (empty)
]
```

This puzzle requires sorting 4 different colors using 2 empty tubes.

## Running the Examples

To run the included examples:

```bash
python water_sort_puzzle.py
```

This will demonstrate three different puzzle scenarios and show the solutions step-by-step.

## Algorithm Details

The solver uses a **Breadth-First Search (BFS)** algorithm to find the optimal solution:

1. **State Representation**: Each state is represented as a list of tubes
2. **Move Generation**: For each state, generate all valid moves according to game rules
3. **State Exploration**: Use BFS to explore the state space systematically
4. **Goal Detection**: Check if the current state is a goal state
5. **Path Tracking**: Keep track of the path from initial state to goal state

### Time Complexity

- **Worst Case**: O(b^d) where b is the branching factor and d is the depth of the solution
- **Space Complexity**: O(b^d) for storing the visited states and queue

## Customization

### Changing Tube Capacity

To change the tube capacity (default is 4):

```python
puzzle = WaterSortPuzzle(initial_state)
puzzle.tube_capacity = 5  # Change to 5 units per tube
```

### Adding Custom Rules

You can extend the `can_pour` method to add custom rules:

```python
def can_pour(self, from_tube, to_tube):
    # Add your custom rules here
    if not super().can_pour(from_tube, to_tube):
        return False
    
    # Example: Prevent pouring to tubes with more than 2 different colors
    if len(set(to_tube)) > 2:
        return False
    
    return True
```

## Requirements

- Python 3.6+
- No external dependencies required

## License

This project is open source and available under the MIT License. 