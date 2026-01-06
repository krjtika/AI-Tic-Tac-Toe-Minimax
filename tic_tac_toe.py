import math

# Game board
board = [" " for _ in range(9)]

# Players
HUMAN = "X"
AI = "O"

# Score tracking
human_wins = 0
ai_wins = 0
draws = 0


def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()


def available_moves():
    return [i for i in range(9) if board[i] == " "]


def check_winner(player):
    win_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]

    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False


def is_draw():
    return " " not in board


def minimax(is_maximizing):
    if check_winner(AI):
        return 1
    if check_winner(HUMAN):
        return -1
    if is_draw():
        return 0

    if is_maximizing:
        best_score = -math.inf
        for move in available_moves():
            board[move] = AI
            score = minimax(False)
            board[move] = " "
            best_score = max(score, best_score)
        return best_score
    else:
        best_score = math.inf
        for move in available_moves():
            board[move] = HUMAN
            score = minimax(True)
            board[move] = " "
            best_score = min(score, best_score)
        return best_score


def ai_move():
    best_score = -math.inf
    best_move = None

    for move in available_moves():
        board[move] = AI
        score = minimax(False)
        board[move] = " "
        if score > best_score:
            best_score = score
            best_move = move

    board[best_move] = AI


def human_move():
    while True:
        try:
            move = int(input("Enter your move (1-9): ")) - 1
            if move in available_moves():
                board[move] = HUMAN
                break
            else:
                print("Invalid move. Try again.")
        except:
            print("Please enter a number between 1 and 9.")


def play_game():
    global human_wins, ai_wins, draws

    for i in range(9):
        board[i] = " "

    print("\nNew Game Started!")
    print_board()

    while True:
        human_move()
        print_board()

        if check_winner(HUMAN):
            print("🎉 You Win!")
            human_wins += 1
            break

        if is_draw():
            print("😐 It's a Draw!")
            draws += 1
            break

        ai_move()
        print("AI played:")
        print_board()

        if check_winner(AI):
            print("🤖 AI Wins!")
            ai_wins += 1
            break

        if is_draw():
            print("😐 It's a Draw!")
            draws += 1
            break


def show_score():
    print("\nScoreboard")
    print(f"Human: {human_wins}")
    print(f"AI: {ai_wins}")
    print(f"Draws: {draws}")


while True:
    play_game()
    show_score()

    choice = input("\nPlay again? (y/n): ").lower()
    if choice != "y":
        print("Thanks for playing ❤️")
        break
