from classes import User, Sudoku, Sudoku_AI, renderers, Maze, Maze_AI, Tic_Tac_Toe_AI, generators
import sys
import re
import random
import copy


user = User()
def main():
    print("""
    Welcome to RETRO QUEST: an ancient digital realm where only the sharpest minds and fastest fingers can prevail.

    This isn't just a game—it's a challenge from the digital guardians of logic, speed, and strategy.

    To become the Master of the Arcade, you must conquer three legendary trials:
    - The Puzzle of Numbers
    - The Maze of Shadows
    - The Game of Minds

    Points are awarded based on your speed, logic, and wit.
    Earn enough, and you will receive the coveted title: Arcade Champion.

    Are you ready to begin your quest?
    """)

    while True:
        response = input("Type start or quit: ").strip().lower()
        if response == "quit":
            sys.exit("See you another time!")
        if response == "start":
            break

    print("""
    You find yourself inside a neon-lit temple, humming with pixelated energy.
    Glowing signs point toward three doors, each pulsing with a different aura.
    Before you can explore further, a figure materializes in front of you.

    👤 THE GREETER:
    "Welcome, traveler. I am the Gatekeeper of the Retro Realm."
    "You must face our three Masters. Each guards a game, and only by besting them will you earn your title."
    "You may speak with any of them in any order. Choose wisely."

    🧠 Sudoku Samurai
    🌀 Maze Master
    🔮 Tic-Tac-Toe Wizard

    Whom will you speak with first?
    """)
    while True:
        response = input("Type the name of the master you want to challenge: ").strip().lower()
        if response == "quit":
            if user.score == 0:
                sys.exit("See you another time!")
            else:
                quit_game()
        elif response == "sudoku samurai":
            print("""
                  🧠 SUDOKU SAMURAI:
                 You approach a calm figure seated beneath a cherry blossom tree made of code.

                 "Ah… the Puzzle of Numbers. Many have tried. Few have succeeded."
                 "Would you like a challenge that bends your brain, or shall I go easy on you?"

                    Choose your difficulty:
                    - Easy (1)
                    - Medium (2)
                    - Hard (3)

                    Once the battle begins, you may call upon my spirit to solve the puzzle—but your score will suffer.
                    The harder the battle, the more points you’ll get! But remember, a great warrior knows his limits.

                  To select the difficulty type "1", "2" or "3".
                  To choose a move type "value - coordinates"; usage:[n - x,y], example:[8 - 3,4].
                  To receive an hint type "help".
                  To undo your last move type "undo"
                  """)
            while True:
                try:
                    difficulty = int(input("Select the difficulty: ").strip())
                    if difficulty in (1, 2, 3):
                        break
                except ValueError:
                    pass

            sudoku_game(difficulty)
            print("""
            👤 THE GREETER RETURNS:
            "Impressive work, traveler. You have conquered one of the ancient challenges."

            "Your journey is not yet complete. Two masters still await your skill and courage."

            "Will you face another game, or do you wish to rest for now?"
            """)
            while True:
                answer = input("Type 'yes' to continue or type 'quit' to leave the Retro Realm: ")
                if answer == "quit":
                    quit_game()
                elif answer == "yes":
                    break

        elif response == "maze master":
            print("""
                  🌀 MAZE MASTER:
                  A swirling portal materializes before you. From it steps a cloaked figure, eyes glowing faintly.

                  "Welcome, wanderer. You stand before the shifting labyrinths of time and space."
                  "Only those with keen minds and fearless hearts may find their way to freedom."

                  Choose your challenge level:
                  - Easy (1)
                  - Medium (2)
                  - Hard (3)

                  Navigate using W (up), A (left), S (down), D (right).
                  Every move counts... and every mistake echoes in the walls.

                  Reach the exit to prove your worth. But beware—some paths are illusions.
                  """)

            while True:
                try:
                    difficulty = int(input("Select the difficulty: ").strip())
                    if difficulty in (1, 2, 3):
                        break
                except ValueError:
                    pass

            maze_game(difficulty)

            print("""
            👤 THE GREETER RETURNS:
            "Well done, traveler. You’ve danced with the shadows and emerged victorious."

            "But your quest is not over. Another master stands ready…"

            "Do you dare challenge more? Or will you rest your soul… for now?"
            """)
            while True:
                answer = input("Type 'yes' to continue or type 'quit' to leave the Retro Realm: ").strip().lower()
                if answer == "quit":
                    quit_game()
                elif answer == "yes":
                    break
        elif response == "tic-tac-toe wizard":
            print("""
                  🔮 TIC-TAC-TOE WIZARD:
                  Before you stands a towering figure robed in shimmering grids and glowing runes.
                  Their eyes scan you like a motherboard reading code.

                  "Ah... the Game of Minds. Deceptively simple, endlessly deep."
                  "Many underestimate it—fewer master it."

                  "Will you play as the noble X, the first to strike?"
                  "Or as the cunning O, the one who counters?"

                  Choose your role wisely:
                  - Play as X (1)
                  - Play as O (2)

                  And tell me... how sharp is your mind today?
                  - Novice (1) — I’ll let my guard down.
                  - Adept (2) — I shall play fair.
                  - Master (3) — You’ll face my full power.

                  Make your move by typing coordinates in the form: row,col
                  Example: 1,2 (means row 1, column 2)
                  """)
            while True:
                try:
                    role_choice = int(input("Do you want to be X (1) or O (2)? ").strip())
                    if role_choice in (1, 2):
                        user_player = 'X' if role_choice == 1 else 'O'
                        break
                except ValueError:
                    pass

            while True:
                try:
                    difficulty = int(input("Select the difficulty (1-3): ").strip())
                    if difficulty in (1, 2, 3):
                        break
                except ValueError:
                    pass

            ai = Tic_Tac_Toe_AI(difficulty)
            tic_tac_toe_game(ai, user_player)  # You should define this game loop

            print("""
            👤 THE GREETER RETURNS:
            "Strategist! You’ve played the game of minds and emerged changed—wiser, sharper."

            "Your destiny inches closer. One by one, the trials fall."

            "But will you take on another now, or do you wish to rest and return another day?"
            """)
            while True:
                answer = input("Type 'yes' to continue or type 'quit' to leave the Retro Realm: ").strip().lower()
                if answer == "quit":
                    quit_game()
                elif answer == "yes":
                    break


def sudoku_game(difficulty):
    difficulty *= 150
    game = Sudoku(difficulty)
    sudoku_master = Sudoku_AI(game.initial_state)
    final_grid = copy.deepcopy(sudoku_master.solve())
    while game.history:
        game.undo()
    while game.state != final_grid:
        print(renderers.colorful(game.to_dokusan_sudoku()))
        move =input("Your move: ").strip().lower()

        if move == "quit":
            quit_game()

        elif match := re.search(r"(\d) - (\d,\d)", move):
            value = int(match.group(1))
            cell = (int(match.group(2)[0]), int(match.group(2)[2]))
            if game.valid(value, cell, game.state):
                game.upload(game.state, cell, value)

            else:
                print("Invalid move")

        elif move == "help":
            print("Here is a hint")
            empty_cells = [(r, c) for r in range(9) for c in range(9) if game.state[r][c] == 0]
            r, c = random.choice(empty_cells)
            correct_number = final_grid[r][c]
            game.upload(game.state, (r, c), correct_number)
            user.unscore += 50

        elif move == "undo":
            game.undo()
        else:
            print("Invalid request. Usage:[n - x,y], example:[8 - 3,4]")

    if difficulty // 150 == 1:
        user.score += 500
    elif difficulty // 150 == 2:
        user.score += 1000
    elif difficulty // 150 == 3:
        user.score += 1500



def maze_game(difficulty):
    game = Maze(difficulty)
    game.print_maze()
    finish = False
    while finish == False:
        move = input("What's your next move? ").strip().upper()
        if move == 'QUIT':
            quit_game()
        elif move == 'SOLVE':
            maze_master = Maze_AI(game.maze)
            while maze_master.frontier:
                node = maze_master.frontier.pop(0)
                if node.position == (len(game.maze) - 2, len(game.maze[0]) - 1):
                    solved_grid = maze_master.path(node, maze_master.grid)
                    game.maze = solved_grid
                    game.print_maze()
                    break
                else:
                    maze_master.add(node)

            finish = True
            print("The AI has solved the maze!")

            if difficulty == 1:
                user.unscore += 1000
            elif difficulty == 2:
                user.unscore += 2500
            elif difficulty == 3:
                user.unscore += 4500
            user.unscore -= (game.moves * 5)
        else:
            try:
                result = game.update_position(move)
                if result == 'FINISHED':
                    print("YOU WON")
                    break
                else:
                    game.print_maze()
                    game.moves += 1

            except:
                pass
    if difficulty == 1:
        user.score += 1000
    elif difficulty == 2:
        user.score += 2500
    elif difficulty == 3:
        user.score += 4500
    user.unscore += (game.moves * 5)


def tic_tac_toe_game(ai, user_player):
    print("""
    🔮 TIC-TAC-TOE WIZARD:
    A storm brews over a glowing chessboard. From the mist appears a robed sorcerer, crackling with static energy.

    "Welcome, brave challenger. We shall duel not once, but thrice, upon the sacred Grid of Eternity."
    "Each battle a memory, each mark a legacy."

    "Three games. Win the most, and you shall earn my respect… and points for your quest."

    Let the first battle begin!
    """)

    win = 0
    for match in range(3):
        print(f"\n✨ Game {match + 1} begins. ✨")
        ai.state = ai.generate_grid()
        while ai.terminal() == False:
            ai.display_board()
            current_player = ai.player()
            if current_player == user_player:
                move = input("Your move, challenger! [format: row,col] ").strip()
                if matches := re.search(r"^(\d),\s*(\d)$", move):
                    row = int(matches.group(1))
                    col = int(matches.group(2))
                    if (row, col) in ai.actions():
                        ai.state[row][col] = user_player
                    else:
                        print("⚠️ That square is already taken. Choose again.")
                        continue
                elif move.lower() == 'quit':
                    quit_game()
                else:
                    print("⚠️ Invalid format. Use: row,col (e.g., 1,2)")
                    continue
            else:
                print("The Wizard plots his move...")
                move = ai.choice()
                ai.state[move[0]][move[1]] = current_player

        ai.display_board()
        winner = ai.winner()
        if winner is None:
            print("🤝 A draw! Neither mind has bested the other. Onward!")
        elif winner == user_player:
            print("🏆 Victory! The sacred grid bends to your will.")
            win += 1
        else:
            print("🌀 Defeat... The wizard grins. 'Clever... but not enough.'")

    print("\n⚖️ Final Results:")
    if win == 3:
        print("🌟 UNSTOPPABLE! A flawless victory. The Wizard bows in awe.")
    elif win == 2:
        print("🔥 A strong win. 'You are a worthy foe,' the Wizard admits.")
    elif win == 1:
        print("😌 A single triumph. 'You have potential, but the grid remains untamed.'")
    else:
        print("💀 Defeated in all matches. The Wizard's laugh echoes in the void...")

    if ai.difficulty == 1:
        points = win * 100
    elif ai.difficulty == 2:
        points = win * 200
    else:
        points = win * 350

    user.score += points

    print("👤 THE GREETER RETURNS:")
    print('"Another challenge complete. The path grows shorter, hero."')


def quit_game():
    score = user.score - user.unscore
    if score < 0:
        score = 0
    print(f"""
    👤 THE GREETER:
    "So, your journey pauses here... for now."

    "You’ve walked the pixelated paths, faced our Masters, and earned {score} points in the Retro Realm."

    "But true mastery is never final. Return, replay, and rise—whenever your spirit calls."

    "Farewell, traveler. Until the screen lights up again..."

    🕹️ THE RETRO REALM AWAITS 🕹️
    """)
    sys.exit()


if __name__ == "__main__":
    main()
