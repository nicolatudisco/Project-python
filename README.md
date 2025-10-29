  RETRO QUEST: ARCADE CHAMPION
     Video Demo:  <https://youtu.be/AL87vdlp4nI>
     Description:
Retro Quest: Arcade Champion is a pure-Python command-line adventure that casts you as a
pixel-punk challenger in a neon-lit temple of three “Masters.” You’ll journey through:

The Puzzle of Numbers (Sudoku Samurai)
The Maze of Shadows (Maze Master)
The Game of Minds (Tic-Tac-Toe Wizard)

I created a mysterious atmosphere throughout the adventure to make the game feel more complete,
and to ensure the experience feels immersive rather than just a standalone coding project.
In various parts of the program you’ll see purely decorative “print” segments that don’t add logic,
but serve to deepen the mood.

Your goal is to earn as many points as possible. You may replay any game at will, gaining points
based on several factors, first and foremost the chosen difficulty. Each Master asks you to select
Easy (1), Medium (2), or Hard (3). The project divides neatly into three sections, one per game.

FIRST SECTION: SUDOKU
The first section is dedicated to the Sudoku challenge. For puzzle generation I used the Dokusan
library—it produces a random 81-digit string (0 means empty) at a given difficulty. I convert it into
a 9×9 grid for gameplay. Moves are validated against Sudoku rules before they’re applied. At each
prompt you can:

undo your last move

request a hint

quit the game

Hints reduce your final score, and quitting zeroes it. Under the hood I implemented a recursive
backtracking solver to power both complete solves and single-cell hints. It assigns each empty cell
a domain of valid numbers, tries them, and backtracks when none work.

SECOND SECTION: MAZE
The second section is devoted to the maze. Here I wrote my own backtracking algorithm—no external
libraries. I start with a grid of walls (“W”) and unvisited cells (“U”). From the entry cell, the solver
chooses a random unvisited neighbor, carves the wall between them, and repeats. When stuck, it
backtracks via a stack until all cells are visited. I then mark the fixed start (“S”) and end (“E”) points.
Player movement is via W/A/S/D, and the entire maze—walls, path, start, end, and player—is rendered
in ANSI color for clarity. The maze size scales with difficulty, and typing ahead is part of the challenge
since terminal interaction isn’t instantaneous. You can also type “solve” to see the optimal path generated
by a simple Breadth-First Search, though solving forfeits your points.

THIRD SECTION: TIC-TAC-TOE
The final section is a classic Tic-Tac-Toe duel. I implemented the minimax algorithm so the AI can play
perfectly, but I sprinkle in randomness to differentiate difficulty levels. You play a best-of-three series,
earning points for each victory. Because each round is quick, this section tests your consistency under
pressure rather than sustained logic.

At the end of each challenge, you can choose to continue or to quit. Upon quitting, the Gatekeeper
announces your total points earned throughout the quest.

All three sections share a central User object tracking your score and any penalties, so your progress
carries seamlessly from trial to trial. Good luck, challenger—may your wits guide you to the title of
Arcade Champion!
