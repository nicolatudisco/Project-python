from dokusan import generators, renderers, generators
from dokusan.boards import Sudoku as DokusanSudoku
from dokusan.boards import BoxSize
import copy
import random

class User():
    def __init__(self):
        self.score = 0
        self.unscore = 0



class Sudoku():
    def __init__(self, difficulty):
        self.dokusan_sudoku = generators.random_sudoku(avg_rank=difficulty)
        self.initial_state = Sudoku.grid_from_puzzle(self.dokusan_sudoku)
        self.move = 0
        self.state = copy.deepcopy(self.initial_state)
        self.history = []

    @staticmethod
    def grid_from_puzzle(puzzle):
        digits = [int(d) for d in str(puzzle)]
        return [digits[i*9:(i+1)*9] for i in range(9)]

    @staticmethod
    def actions(grid):
        actions = set()
        for i in range(9):
            for j in range(9):
                if grid[i][j] == 0:
                    actions.add((i,j))
        return actions

    @staticmethod
    def valid(number, action, grid):
        if action not in Sudoku.actions(grid):
            return False
        if number in grid[action[0]]:
            return False
        if number in [grid[i][action[1]] for i in range(9)]:
            return False
        start_row = (action[0] // 3) * 3
        start_col = (action[1] // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if grid[r][c] == number:
                    return False
        return True

    def upload(self, grid, action, number):
        if self.move == 0:
            self.state = self.initial_state
            self.move = 0

        self.history.append(copy.deepcopy(grid))
        grid[action[0]][action[1]] = number
        self.state = grid
        self.move += 1

    def undo(self):
        if self.history:
            self.state = self.history.pop()
            self.move -= 1
        else:
            print("No moves to undo.")

    def to_dokusan_sudoku(self):
        box_size = BoxSize(3, 3)
        return DokusanSudoku.from_list(self.state, box_size=box_size)



class Sudoku_AI():
    def __init__(self, initial_state):
        self.state = copy.deepcopy(initial_state)


    def valid(self, number, cell):
        if number in self.state[cell[0]] or number in [self.state[i][cell[1]] for i in range(9)]:
            return False
        start_row = (cell[0] // 3) * 3
        start_col = (cell[1] // 3) * 3
        for r in range(start_row, start_row + 3):
            for c in range(start_col, start_col + 3):
                if self.state[r][c] == number:
                    return False
        return True

    def return_domain(self, cell):
        domain = set()
        for n in range(1, 10):
            if self.valid(n, cell):
                domain.add(n)
        if domain:
            return domain
        return []

    def empty_cell(self):
        for i in range(9):
            for j in range(9):
                if self.state[i][j] == 0:
                    return (i, j)

    def solve(self):
        cell = self.empty_cell()
        if not cell:
            return self.state

        domain = self.return_domain(cell)
        for value in domain:
            self.state[cell[0]][cell[1]] = value
            if self.solve():
                return self.state
            self.state[cell[0]][cell[1]] = 0

        return False



class Maze():
    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.grid = self.generate_grid()
        self.maze = self.generate_maze()
        self.maze[1][0] = 'S'
        self.maze[-2][-1] = 'E'
        self.maze[-2][-2] = ' '
        self.player_position = None
        self.moves = 0


    def generate_grid(self):
        width = (int(self.difficulty) * 25)
        if (width % 2) == 0:
            width = width + 1
        height = width
        grid = []
        for row in range(height):
            line = []
            for col in range(width):
                if col % 2 == 1 and row % 2 == 1:
                    line.append('U')
                else:
                    line.append('W')
            grid.append(line)
        return grid

    def generate_maze(self):
        stack = [(1, 1)]
        current_row, current_col = 1, 1
        while stack:
            self.grid[current_row][current_col] = ' '
            possible_neighbors = [
                (current_row - 2, current_col),
                (current_row + 2, current_col),
                (current_row, current_col - 2),
                (current_row, current_col + 2)
            ]
            valid_neighbors = [
                (r, c)
                for r, c in possible_neighbors
                if 0 <= r < len(self.grid) and 0 <= c < len(self.grid[0]) and self.grid[r][c] == 'U'
            ]
            if not valid_neighbors:
                if stack:
                    new_cell = stack.pop()
                    current_row = new_cell[0]
                    current_col = new_cell[1]
            else:
                new_row, new_col = random.choice(valid_neighbors)
                stack.append((new_row, new_col))
                wall = ((current_row + new_row) // 2, (current_col + new_col) // 2)
                self.grid[wall[0]][wall[1]] = ' '
                current_row = new_row
                current_col = new_col

        return self.grid


    def update_position(self, direction):
        possible_moves = ['W', 'A', 'S', 'D']
        if direction not in possible_moves:
            print("Invalid command")
        else:
            if not self.player_position:
                row, col = (1, 0)
            else:
                row, col = self.player_position[0], self.player_position[1]

            if direction == 'W':  # Up
                new_row, new_col = row - 1, col
            elif direction == 'S':  # Down
                new_row, new_col = row + 1, col
            elif direction == 'A':  # Left
                new_row, new_col = row, col - 1
            elif direction == 'D':  # Right
                new_row, new_col = row, col + 1

            if 0 <= new_row < len(self.maze) and 0 <= new_col < len(self.maze[0]) and self.maze[new_row][new_col] != 'W':
                self.player_position = (new_row, new_col)
            else:
                print("Invalid move")

            if self.maze[new_row][new_col] == 'E':
                return 'FINISHED'




    def print_maze(self):
        GREEN_BG = "\033[42m"  # Green background
        YELLOW_BG = "\033[43m"  # Yellow background
        BLUE_BG = "\033[44m"
        BLACK_BG = "\033[40m"  # Black background (for the path)
        WHITE_BG = "\033[47m"  # White background (for walls)
        RESET = "\033[0m"  # Reset to default
        grid = self.maze
        player_position = self.player_position
        height = len(grid)
        width = len(grid[0])
        for row in range(height):
            for col in range(width):
                if (row, col) == player_position:
                    # Player position
                    print(BLUE_BG + " " + RESET, end="")
                elif grid[row][col] == 'S':
                    # Start
                    print(YELLOW_BG + " " + RESET, end="")
                elif grid[row][col] == 'E':
                    # End (exit)
                    print(GREEN_BG + " " + RESET, end="")
                elif grid[row][col] == 'W':
                    # Wall
                    print(WHITE_BG + " " + RESET, end="")
                else:
                    # Path
                    print(BLACK_BG + " " + RESET, end="")
            print()



class Maze_AI():

    class Node():
        def __init__(self, position, parent=None):
            self.position = position
            self.parent = parent

    # Breadth-First Search algorithm
    def __init__(self, grid):
        first_node = Maze_AI.Node((1, 0))
        self.frontier = [first_node]  #this is a queue frontier
        self.grid = grid


    def add(self, current_node):
        current_row = current_node.position[0]
        current_col = current_node.position[1]
        self.grid[current_row][current_col] = 'V'
        possible_neighbors = [
            (current_row - 1, current_col),
            (current_row + 1, current_col),
            (current_row, current_col - 1),
            (current_row, current_col + 1)
        ]
        valid_neighbors = []
        for r, c in possible_neighbors:
            if 0 <= r < len(self.grid) and 0 <= c < len(self.grid[0]) and self.grid[r][c] in [' ', 'E']:
                new_node = Maze_AI.Node((r, c), current_node)
                valid_neighbors.append(new_node)

        if valid_neighbors:
            self.frontier.extend(valid_neighbors)

    def path(self, node, grid):
        path = [node]
        while True:
            if node.parent:
                path.insert(0, node.parent)
                node = node.parent
            else:
                break

        for nodes in path:
            r,c = nodes.position
            grid[r][c] = 'S'

        return grid


class Tic_Tac_Toe_AI():
    X = "X"
    O = "O"
    EMPTY = None

    def __init__(self, difficulty):
        self.difficulty = difficulty
        self.state = self.generate_grid()
        self.match = 1

    def generate_grid(self):
        return [[self.EMPTY, self.EMPTY, self.EMPTY],
                [self.EMPTY, self.EMPTY, self.EMPTY],
                [self.EMPTY, self.EMPTY, self.EMPTY]]

    def player(self, board=None):
        board = board or self.state
        X_count = 0
        O_count = 0
        for row in board:
            for col in row:
                if col == 'X':
                    X_count += 1
                elif col == 'O':
                    O_count += 1

        if X_count > O_count:
            return 'O'

        else:
            return 'X'

    def actions(self, board=None):
        actions = set()
        board = board or self.state
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == self.EMPTY:
                    actions.add((i, j))
        return actions

    def update(self, action):
        self.state[action[0]][action[1]] = self.player()

    def winner(self, board=None):
        board = board or self.state
        # control colums
        X_count = 0
        O_count = 0
        for i in range(3):
            for j in range(3):
                if board[j][i] == 'X':
                    X_count += 1
                elif board[j][i] == 'O':
                    O_count += 1
            if X_count == 3:
                return 'X'
            elif O_count == 3:
                return 'O'
            else:
                X_count = 0
                O_count = 0


        # control rows
        X_count = 0
        O_count = 0
        for i in range(3):
            for j in range(3):
                if board[i][j] == 'X':
                    X_count += 1
                elif board[i][j] == 'O':
                    O_count += 1
            if X_count == 3:
                return 'X'
            elif O_count == 3:
                return 'O'
            else:
                X_count = 0
                O_count = 0


    # control a diagonal
        X_count = 0
        O_count = 0
        i = 0
        j = 0
        for q in range(3):
            if board[i][j] == 'X':
                X_count += 1
            elif board[i][j] == 'O':
                O_count += 1
            i += 1
            j += 1
        if X_count == 3:
            return 'X'
        elif O_count == 3:
            return 'O'


    # control the other diagonal
        X_count = 0
        O_count = 0
        i = 2
        j = 0
        for q in range(3):
            if board[i][j] == 'X':
                X_count += 1
            elif board[i][j] == 'O':
                O_count += 1
            i -= 1
            j += 1
        if X_count == 3:
            return 'X'
        elif O_count == 3:
            return 'O'

    # no winner
        return None

    def terminal(self, board=None):
        board = board or self.state
        if self.winner(board) or not self.actions(board):
            return True
        return False


    def utility(self, board=None):
        board = board or self.state
        w = self.winner(board)
        if w == 'X':
            return 1
        elif w == 'O':
            return -1
        else:
            return 0

    @staticmethod
    def result(board, action, player):
        new_board = copy.deepcopy(board)
        new_board[action[0]][action[1]] = player
        return new_board


    def helper(self, board):
        if self.terminal(board):
            return self.utility(board)
        current_player = self.player(board)
        if current_player == 'X':
            actions = self.actions(board)
            best_value = -5
            for action in actions:
                new_board = self.result(board, action, current_player)
                value = self.helper(new_board)
                best_value = max(best_value, value)

            return best_value

        else:
            actions = self.actions(board)
            best_value = 5
            for action in actions:
                new_board = self.result(board, action, current_player)
                value = self.helper(new_board)
                best_value = min(best_value, value)

            return best_value


    def minimax(self, board=None):
        board = board or self.state
        if self.terminal(board):
            return None

        current = self.player(board)
        best_action = None

        if current == 'X':
            best_value = float('-inf')
            for action in self.actions(board):
                new_board = self.result(board, action, current)
                value = self.helper(new_board)
                if value > best_value:
                    best_value = value
                    best_action = action

        else:  # current == 'O'
            best_value = float('inf')
            for action in self.actions(board):
                new_board = self.result(board, action, current)
                value = self.helper(new_board)
                if value < best_value:
                    best_value = value
                    best_action = action

        return best_action

    def choice(self, board=None):
        board = board or self.state
        if random.random() < (0.6 + (self.difficulty * 0.1)):
            return self.minimax(board)
        else:
            return random.choice(list(self.actions(board)))

    def display_board(self, board=None):
        board = board or self.state
        symbols = {self.EMPTY: " ", "X": "X", "O": "O"}

        for i, row in enumerate(board):
            print(" | ".join(symbols[cell] for cell in row))
            if i < 2:
                print("---------")
        print()


