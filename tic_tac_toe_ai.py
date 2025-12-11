# Unbeatable Tic-Tac-Toe AI using Minimax Algorithm

# Board initialization
board = [" " for _ in range(9)]

# Function to print the board
def print_board():
    print()
    print("-------------")
    for i in range(3):
        print("|", board[3*i], "|", board[3*i+1], "|", board[3*i+2], "|")
        print("-------------")
    print()

# Check for empty positions
def empty_spots(board):
    return [i for i, spot in enumerate(board) if spot == " "]

# Check winner
def check_winner(board, player):
    win_patterns = [
        [0,1,2], [3,4,5], [6,7,8],  # rows
        [0,3,6], [1,4,7], [2,5,8],  # columns
        [0,4,8], [2,4,6]            # diagonals
    ]
    for pattern in win_patterns:
        if board[pattern[0]] == board[pattern[1]] == board[pattern[2]] == player:
            return True
    return False

# Check if game is over
def game_over(board):
    return check_winner(board, "X") or check_winner(board, "O") or " " not in board

# Minimax algorithm
def minimax(board, depth, is_maximizing):
    if check_winner(board, "X"):
        return 1
    if check_winner(board, "O"):
        return -1
    if " " not in board:
        return 0  # Tie

    if is_maximizing:
        best_score = -9999
        for spot in empty_spots(board):
            board[spot] = "X"
            score = minimax(board, depth + 1, False)
            board[spot] = " "
            if score > best_score:
                best_score = score
        return best_score

    else:
        best_score = 9999
        for spot in empty_spots(board):
            board[spot] = "O"
            score = minimax(board, depth + 1, True)
            board[spot] = " "
            if score < best_score:
                best_score = score
        return best_score

# AI best move
def best_move():
    best_score = -9999
    move = None
    for spot in empty_spots(board):
        board[spot] = "X"
        score = minimax(board, 0, False)
        board[spot] = " "
        if score > best_score:
            best_score = score
            move = spot
    return move

# Main game loop
def play_game():
    print("Welcome to Tic-Tac-Toe!")
    print("You are O. The AI is X.")
    print_board()

    while not game_over(board):
        # Human turn
        user_move = int(input("Enter your move (1-9): ")) - 1

        if board[user_move] != " ":
            print("Invalid move! Try again.")
            continue

        board[user_move] = "O"
        print_board()

        # Check if human won
        if check_winner(board, "O"):
            print("You win!")
            return

        # AI turn
        if not game_over(board):
            print("AI is thinking...")
            ai_move = best_move()
            board[ai_move] = "X"
            print_board()

        # Check if AI won
        if check_winner(board, "X"):
            print("AI wins! You cannot beat me.")
            return

    print("It's a tie!")

# Run the game
play_game()
