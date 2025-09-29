#!/usr/bin/env python3
"""
Additional test examples for the Water Sort Puzzle solver.
This file demonstrates various puzzle configurations and edge cases.
"""

from water_sort_puzzle import solve_water_sort_puzzle, WaterSortPuzzle

def test_simple_3_color_puzzle():
    """Test a simple 3-color puzzle."""
    print("=== Test: Simple 3-Color Puzzle ===")
    
    initial_state = [
        ['R', 'G', 'B', 'R'],  # Tube 0
        ['G', 'B', 'R', 'G'],  # Tube 1
        ['B', 'R', 'G', 'B'],  # Tube 2
        [],                    # Tube 3 (empty)
        []                     # Tube 4 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=50000, timeout_seconds=60)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_complex_color_puzzle():
    """Test the complex puzzle with named colors."""
    print("=== Test: Complex Color Puzzle ===")
    
    initial_state = [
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
    
    # This is a complex puzzle, so we'll use longer timeout
    solution = solve_water_sort_puzzle(initial_state, max_iterations=200000, timeout_seconds=300)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_impossible_puzzle():
    """Test a puzzle that has no solution."""
    print("=== Test: Impossible Puzzle ===")
    
    # This puzzle has no solution because there are too many colors
    # and not enough empty tubes
    initial_state = [
        ['R', 'G', 'B', 'Y'],  # Tube 0
        ['R', 'G', 'B', 'Y'],  # Tube 1
        ['R', 'G', 'B', 'Y'],  # Tube 2
        ['R', 'G', 'B', 'Y'],  # Tube 3
        ['R', 'G', 'B', 'Y'],  # Tube 4
        []                     # Tube 5 (only 1 empty tube for 5 colors)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=10000, timeout_seconds=30)
    print(f"Solution: {'Found' if solution else 'No solution exists'}")
    print()

def test_already_solved_puzzle():
    """Test a puzzle that's already solved."""
    print("=== Test: Already Solved Puzzle ===")
    
    initial_state = [
        ['R', 'R', 'R', 'R'],  # Tube 0 (complete)
        ['G', 'G', 'G', 'G'],  # Tube 1 (complete)
        ['B', 'B', 'B', 'B'],  # Tube 2 (complete)
        []                     # Tube 3 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=1000, timeout_seconds=10)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_partially_solved_puzzle():
    """Test a puzzle that's partially solved."""
    print("=== Test: Partially Solved Puzzle ===")
    
    initial_state = [
        ['R', 'R', 'R', 'R'],  # Tube 0 (complete)
        ['G', 'B', 'G', 'B'],  # Tube 1 (mixed)
        ['B', 'G', 'B', 'G'],  # Tube 2 (mixed)
        []                     # Tube 3 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=50000, timeout_seconds=60)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_large_puzzle():
    """Test a larger puzzle with more tubes."""
    print("=== Test: Large Puzzle (6 colors) ===")
    
    initial_state = [
        ['R', 'G', 'B', 'Y'],  # Tube 0
        ['P', 'O', 'R', 'G'],  # Tube 1
        ['B', 'Y', 'P', 'O'],  # Tube 2
        ['Y', 'P', 'O', 'R'],  # Tube 3
        ['G', 'B', 'Y', 'P'],  # Tube 4
        ['O', 'R', 'G', 'B'],  # Tube 5
        [],                    # Tube 6 (empty)
        []                     # Tube 7 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=100000, timeout_seconds=120)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_custom_colors():
    """Test with custom color names."""
    print("=== Test: Custom Color Names ===")
    
    initial_state = [
        ['Red', 'Blue', 'Red', 'Blue'],      # Tube 0
        ['Blue', 'Red', 'Blue', 'Red'],      # Tube 1
        [],                                  # Tube 2 (empty)
        []                                   # Tube 3 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=10000, timeout_seconds=30)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_minimal_puzzle():
    """Test a minimal puzzle with just 2 tubes."""
    print("=== Test: Minimal Puzzle (2 tubes) ===")
    
    initial_state = [
        ['R', 'B', 'R', 'B'],  # Tube 0
        []                     # Tube 1 (empty)
    ]
    
    solution = solve_water_sort_puzzle(initial_state, max_iterations=1000, timeout_seconds=10)
    print(f"Solution length: {len(solution) if solution else 'No solution'}")
    print()

def test_custom_tube_capacity():
    """Test with custom tube capacity."""
    print("=== Test: Custom Tube Capacity (5 units) ===")
    
    initial_state = [
        ['R', 'B', 'R', 'B', 'R'],  # Tube 0
        ['B', 'R', 'B', 'R', 'B'],  # Tube 1
        []                           # Tube 2 (empty)
    ]
    
    puzzle = WaterSortPuzzle(initial_state, max_iterations=50000, timeout_seconds=60)
    puzzle.tube_capacity = 5  # Change capacity to 5
    
    solution = puzzle.solve()
    if solution:
        puzzle.print_solution()
    else:
        print("No solution found!")
    print()

def test_timeout_scenario():
    """Test a scenario that might timeout."""
    print("=== Test: Timeout Scenario ===")
    
    # Create a puzzle that's likely to take a long time
    initial_state = [
        ['R', 'G', 'B', 'Y'],  # Tube 0
        ['P', 'O', 'R', 'G'],  # Tube 1
        ['B', 'Y', 'P', 'O'],  # Tube 2
        ['Y', 'P', 'O', 'R'],  # Tube 3
        ['G', 'B', 'Y', 'P'],  # Tube 4
        ['O', 'R', 'G', 'B'],  # Tube 5
        ['R', 'G', 'B', 'Y'],  # Tube 6
        ['P', 'O', 'R', 'G'],  # Tube 7
        [],                    # Tube 8 (empty)
        []                     # Tube 9 (empty)
    ]
    
    # Use a very short timeout to test timeout functionality
    solution = solve_water_sort_puzzle(initial_state, max_iterations=1000, timeout_seconds=5)
    print(f"Solution: {'Found' if solution else 'No solution (possibly timed out)'}")
    print()

def run_all_tests():
    """Run all test cases."""
    print("Running Water Sort Puzzle Test Suite")
    print("=" * 50)
    print()
    
    test_simple_3_color_puzzle()
    test_already_solved_puzzle()
    test_partially_solved_puzzle()
    test_custom_colors()
    test_minimal_puzzle()
    test_custom_tube_capacity()
    test_impossible_puzzle()
    test_large_puzzle()
    test_timeout_scenario()
    
    # Run the complex puzzle last as it might take a while
    print("Running complex puzzle test (this might take a while)...")
    test_complex_color_puzzle()
    
    print("All tests completed!")

if __name__ == "__main__":
    run_all_tests() 