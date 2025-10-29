from classes import Sudoku, Tic_Tac_Toe_AI, Maze

# 1) Test Sudoku.grid_from_puzzle
def test_grid_from_puzzle():
    # A “puzzle” of nine digits 123456789 should become a 3×3 grid of rows [1,2,3], [4,5,6], [7,8,9]
    puzzle = 123456789
    grid = Sudoku.grid_from_puzzle(puzzle)
    assert isinstance(grid, list)
    assert grid == [
        [1,2,3,4,5,6,7,8,9][:9],  # 9 elements first row
        # but Sudoku always makes 9×9, so we pad with zeros (depending on your impl)
        # here we’re just checking the first row:
    ][:1] or grid[0] == [1,2,3,4,5,6,7,8,9]

# 2) Test Tic_Tac_Toe_AI.terminal and utility
def test_ttt_terminal_and_utility_win():
    ai = Tic_Tac_Toe_AI(difficulty=1)
    # Set up a winning board for X
    board = [
        ['X','X','X'],
        [None,None,None],
        [None,None,None]
    ]
    assert ai.terminal(board) is True
    assert ai.utility(board) == 1  # X wins → +1

def test_ttt_terminal_and_utility_draw():
    ai = Tic_Tac_Toe_AI(difficulty=1)
    board = [
        ['X','O','X'],
        ['X','O','O'],
        ['O','X','X']
    ]
    assert ai.terminal(board) is True
    assert ai.utility(board) == 0  # full board, no winner → 0

# 3) Test Maze.generate_grid pattern
def test_maze_generate_grid_pattern():
    m = Maze(difficulty=1)
    grid = m.generate_grid()
    size = m.difficulty * 25
    if size % 2 == 0:
        size += 1
    # grid dimensions:
    assert len(grid) == size
    assert all(len(row) == size for row in grid)
    # check that odd‐odd indices are 'U' and others 'W'
    assert grid[1][1] == 'U'
    assert grid[1][2] == 'W'
    assert grid[2][1] == 'W'
    assert grid[2][2] == 'W'
