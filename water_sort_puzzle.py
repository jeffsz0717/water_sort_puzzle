from typing import List, Tuple, Optional, Set
from collections import deque
import copy
import time

class WaterSortPuzzle:
    """
    A solver for the water sort puzzle game.
    
    The puzzle consists of tubes filled with colored water. The goal is to sort
    the colors so that each tube contains only one color (or is empty).
    """
    
    def __init__(self, initial_state: List[List[str]], max_iterations: int = 100000, timeout_seconds: int = 30):
        """
        Initialize the puzzle with an initial state.
        
        Args:
            initial_state: List of tubes, where each tube is a list of colors
                          from bottom to top. Empty tubes are empty lists.
            max_iterations: Maximum number of iterations before giving up
            timeout_seconds: Maximum time in seconds before giving up
        """
        self.initial_state = [tube[:] for tube in initial_state]
        self.tube_capacity = 4  # Standard capacity for water sort puzzle
        self.solution_path = []
        self.max_iterations = max_iterations
        self.timeout_seconds = timeout_seconds
        
    def is_goal_state(self, state: List[List[str]]) -> bool:
        """
        Check if the current state is a goal state.
        
        A goal state is reached when each tube contains only one color
        (or is empty).
        """
        for tube in state:
            if len(tube) == 0:
                continue
            if len(tube) < self.tube_capacity:
                return False
            if not all(color == tube[0] for color in tube):
                return False
        return True
    
    def is_tube_complete(self, tube: List[str]) -> bool:
        """Check if a tube is complete (full of same color)."""
        return len(tube) == self.tube_capacity and all(color == tube[0] for color in tube)
    
    def can_pour(self, from_tube: List[str], to_tube: List[str]) -> bool:
        """
        Check if it's possible to pour from one tube to another.
        
        Rules:
        1. Can't pour from an empty tube
        2. Can't pour to a full tube
        3. Can only pour to a tube with the same top color or an empty tube
        4. Can only pour the top color of the source tube
        """
        if not from_tube or len(to_tube) >= self.tube_capacity:
            return False
            
        if not to_tube:
            return True
            
        return from_tube[-1] == to_tube[-1]
    
    def get_valid_moves(self, state: List[List[str]]) -> List[Tuple[int, int]]:
        """
        Get all valid moves from the current state.
        
        Returns:
            List of tuples (from_tube_index, to_tube_index)
        """
        moves = []
        
        for i, from_tube in enumerate(state):
            # Skip if tube is empty or already complete
            if not from_tube or self.is_tube_complete(from_tube):
                continue
                
            for j, to_tube in enumerate(state):
                if i == j:
                    continue
                    
                if self.can_pour(from_tube, to_tube):
                    moves.append((i, j))
                    
        return moves
    
    def apply_move(self, state: List[List[str]], from_idx: int, to_idx: int) -> List[List[str]]:
        """
        Apply a move to the state and return the new state.
        
        Args:
            state: Current state
            from_idx: Index of source tube
            to_idx: Index of destination tube
            
        Returns:
            New state after applying the move
        """
        new_state = [tube[:] for tube in state]
        from_tube = new_state[from_idx]
        to_tube = new_state[to_idx]
        
        # Find how many balls of the same color we can pour
        color = from_tube[-1]
        count = 0
        for ball in reversed(from_tube):
            if ball == color:
                count += 1
            else:
                break
                
        # Limit by available space in destination tube
        available_space = self.tube_capacity - len(to_tube)
        count = min(count, available_space)
        
        # Perform the pour
        for _ in range(count):
            to_tube.append(from_tube.pop())
            
        return new_state
    
    def state_to_tuple(self, state: List[List[str]]) -> Tuple[Tuple[str, ...], ...]:
        """Convert state to tuple for hashing in visited set."""
        return tuple(tuple(tube) for tube in state)
    
    def print_progress(self, iteration: int, queue_size: int, visited_size: int, current_depth: int):
        """Print progress information."""
        print(f"Progress: Iteration {iteration:,}, Queue size: {queue_size:,}, "
              f"Visited states: {visited_size:,}, Current depth: {current_depth}")
    
    def solve(self) -> Optional[List[Tuple[int, int]]]:
        """
        Solve the water sort puzzle using BFS with progress tracking.
        
        Returns:
            List of moves (from_tube, to_tube) to reach the solution,
            or None if no solution exists
        """
        print("Starting puzzle solver...")
        print(f"Initial state has {len(self.initial_state)} tubes")
        print(f"Max iterations: {self.max_iterations:,}")
        print(f"Timeout: {self.timeout_seconds} seconds")
        print("-" * 50)
        
        if self.is_goal_state(self.initial_state):
            print("Puzzle is already solved!")
            return []
            
        queue = deque([(self.initial_state, [])])
        visited = {self.state_to_tuple(self.initial_state)}
        
        start_time = time.time()
        iteration = 0
        last_progress_time = start_time
        
        while queue:
            iteration += 1
            current_time = time.time()
            
            # Check timeout
            if current_time - start_time > self.timeout_seconds:
                print(f"\n❌ TIMEOUT: Solver exceeded {self.timeout_seconds} seconds")
                print(f"Explored {iteration:,} iterations, {len(visited):,} states")
                return None
            
            # Check max iterations
            if iteration > self.max_iterations:
                print(f"\n❌ MAX ITERATIONS: Solver exceeded {self.max_iterations:,} iterations")
                print(f"Explored {len(visited):,} states in {current_time - start_time:.2f} seconds")
                return None
            
            # Print progress every 5 seconds
            if current_time - last_progress_time > 5:
                self.print_progress(iteration, len(queue), len(visited), len(queue[0][1]) if queue else 0)
                last_progress_time = current_time
            
            current_state, path = queue.popleft()
            current_depth = len(path)
            
            # Print checkpoint every 1000 iterations
            if iteration % 1000 == 0:
                print(f"Checkpoint {iteration//1000}: Depth {current_depth}, "
                      f"Queue: {len(queue):,}, Visited: {len(visited):,}")
            
            valid_moves = self.get_valid_moves(current_state)
            
            for from_idx, to_idx in valid_moves:
                new_state = self.apply_move(current_state, from_idx, to_idx)
                state_tuple = self.state_to_tuple(new_state)
                
                if state_tuple not in visited:
                    visited.add(state_tuple)
                    new_path = path + [(from_idx, to_idx)]
                    
                    if self.is_goal_state(new_state):
                        elapsed_time = current_time - start_time
                        print(f"\n✅ SOLUTION FOUND!")
                        print(f"Solved in {len(new_path)} moves")
                        print(f"Explored {iteration:,} iterations, {len(visited):,} states")
                        print(f"Time taken: {elapsed_time:.2f} seconds")
                        self.solution_path = new_path
                        return new_path
                        
                    queue.append((new_state, new_path))
        
        elapsed_time = time.time() - start_time
        print(f"\n❌ NO SOLUTION: Explored all possible states")
        print(f"Explored {iteration:,} iterations, {len(visited):,} states")
        print(f"Time taken: {elapsed_time:.2f} seconds")
        return None
    
    def print_solution(self):
        """Print the solution in a readable format."""
        if not self.solution_path:
            print("No solution found!")
            return
            
        print(f"Solution found in {len(self.solution_path)} moves:")
        print("Initial state:")
        self.print_state(self.initial_state)
        
        current_state = [tube[:] for tube in self.initial_state]
        
        for i, (from_idx, to_idx) in enumerate(self.solution_path, 1):
            print(f"\nMove {i}: Pour from tube {from_idx} to tube {to_idx}")
            current_state = self.apply_move(current_state, from_idx, to_idx)
            self.print_state(current_state)
    
    def print_state(self, state: List[List[str]]):
        """Print the current state of the puzzle."""
        max_height = max(len(tube) for tube in state) if state else 0
        
        for height in range(max_height - 1, -1, -1):
            for tube in state:
                if height < len(tube):
                    print(f" [{tube[height]}]", end="")
                else:
                    print(" [ ]", end="")
            print()
            
        # Print tube numbers
        for i in range(len(state)):
            print(f"  {i} ", end="")
        print()


def solve_water_sort_puzzle(initial_state: List[List[str]], max_iterations: int = 100000, timeout_seconds: int = 30) -> Optional[List[Tuple[int, int]]]:
    """
    Solve a water sort puzzle.
    
    Args:
        initial_state: List of tubes, where each tube is a list of colors
                      from bottom to top. Empty tubes are empty lists.
        max_iterations: Maximum number of iterations before giving up
        timeout_seconds: Maximum time in seconds before giving up
    
    Returns:
        List of moves (from_tube, to_tube) to reach the solution,
        or None if no solution exists
    """
    puzzle = WaterSortPuzzle(initial_state, max_iterations, timeout_seconds)
    solution = puzzle.solve()
    if solution:
        puzzle.print_solution()
    return solution


# Example usage and test cases
if __name__ == "__main__":
    # Example 1: Simple puzzle
    print("=== Example 1: Simple Puzzle ===")
    initial_state_1 = [
        ['DarkBlue', 'Brown', 'Green', 'Red'],
        ['Orange', 'Purple', 'Red', 'Pink'],
        ['DarkGreen', 'Pink', 'Green', 'DarkGreen'],
        ['DarkBlue', 'Brown', 'Orange', 'SkyBlue'],                   
        ['Red', 'DarkBlue', 'SkyBlue', 'Orange'],             
        ['Brown', 'Yellow', 'Purple', 'Yellow'],             
        ['Purple', 'DarkGreen', 'Pink', 'SkyBlue'],             
        ['Orange', 'SkyBlue', 'Red', 'Green'], 
        ['Brown', 'Yellow', 'Pink', 'Purple'], 
        ['DarkBlue', 'Green', 'Yellow', 'Green'],
        [],
        []
    ]
    
    solution_1 = solve_water_sort_puzzle(initial_state_1, max_iterations=10000000, timeout_seconds=3600)
    
    print("\n" + "="*50 + "\n")
    
    # Example 2: More complex puzzle
    print("=== Example 2: More Complex Puzzle ===")
    initial_state_2 = [
        ['Red', 'Green', 'Yellow', 'Red'],  # Tube 0
        ['Green', 'Blue', 'Red', 'Yellow'],  # Tube 1
        ['Red', 'Blue', 'Green', 'Blue'],  # Tube 2
        ['Yellow', 'Green', 'Blue', 'Yellow'],  # Tube 3
        [],                    # Tube 4 (empty)
    ]
    
    solution_2 = solve_water_sort_puzzle(initial_state_2)
    
    print("\n" + "="*50 + "\n")
    
    # Example 3: Already solved puzzle
    print("=== Example 3: Already Solved Puzzle ===")
    initial_state_3 = [
        ['R', 'R', 'R', 'R'],  # Tube 0 (complete)
        ['B', 'B', 'B', 'B'],  # Tube 1 (complete)
        ['G', 'G', 'G', 'G'],  # Tube 2 (complete)
        []                     # Tube 3 (empty)
    ]
    
    solution_3 = solve_water_sort_puzzle(initial_state_3) 