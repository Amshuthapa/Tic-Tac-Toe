import random
import os.path
import json
random.seed()

def draw_board(board):
    print("\n    1   2   3")
    print("  +---+---+---+")
    print(f"1 | {board[0][0]} | {board[0][1]} | {board[0][2]} |")
    print("  +---+---+---+")
    print(f"2 | {board[1][0]} | {board[1][1]} | {board[1][2]} |")
    print("  +---+---+---+")
    print(f"3 | {board[2][0]} | {board[2][1]} | {board[2][2]} |")
    print("  +---+---+---+\n")

def welcome(board):
    print("Welcome to Noughts and Crosses!")
    print("The board layout is shown below:")
    draw_board(board)
    print("When prompted, enter the number corresponding to the square you want.")

def initialise_board(board):
    return [[' ' for _ in range(3)] for _ in range(3)]
    
def get_player_move(board):
    while True:
        try:
            cell = int(input("Enter the number of the square (1-9): "))
            if cell < 1 or cell > 9:
                print("Please enter a number between 1 and 9.")
                continue
                
            row = (cell - 1) // 3
            col = (cell - 1) % 3
            
            if board[row][col] != ' ':
                print("That cell is already occupied. Try again.")
                continue
                
            return row, col
        except ValueError:
            print("Please enter a valid number.")

def choose_computer_move(board):
    # First check if computer can win
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                if check_for_win(board, 'O'):
                    board[i][j] = ' '
                    return i, j
                board[i][j] = ' '
    
    # Then check if player can win and block
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'X'
                if check_for_win(board, 'X'):
                    board[i][j] = ' '
                    return i, j
                board[i][j] = ' '
    
    # Choose center if available
    if board[1][1] == ' ':
        return 1, 1
    
    # Choose a random corner
    corners = [(0, 0), (0, 2), (2, 0), (2, 2)]
    random.shuffle(corners)
    for i, j in corners:
        if board[i][j] == ' ':
            return i, j
    
    # Choose any available space
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                return i, j
    
    return -1, -1  # Shouldn't reach here if check_for_draw is called first

def check_for_win(board, mark):
    # Check rows
    for row in board:
        if all(cell == mark for cell in row):
            return True
    
    # Check columns
    for col in range(3):
        if all(board[row][col] == mark for row in range(3)):
            return True
    
    # Check diagonals
    if board[0][0] == mark and board[1][1] == mark and board[2][2] == mark:
        return True
    if board[0][2] == mark and board[1][1] == mark and board[2][0] == mark:
        return True
    
    return False

def check_for_draw(board):
    for row in board:
        if ' ' in row:
            return False
    return True
        
def play_game(board):
    board = initialise_board(board)
    draw_board(board)
    
    while True:
        # Player's turn
        row, col = get_player_move(board)
        board[row][col] = 'X'
        draw_board(board)
        
        if check_for_win(board, 'X'):
            return 1
        if check_for_draw(board):
            return 0
        
        # Computer's turn
        print("Computer is thinking...")
        row, col = choose_computer_move(board)
        board[row][col] = 'O'
        draw_board(board)
        
        if check_for_win(board, 'O'):
            return -1
        if check_for_draw(board):
            return 0

def menu():
    while True:
        print("\nMenu:")
        print("1 - Play the game")
        print("2 - Save score in file 'leaderboard.txt'")
        print("3 - Load and display the scores from the 'leaderboard.txt'")
        print("q - End the program")
        
        choice = input("Enter your choice: ").strip().lower()
        if choice in ['1', '2', '3', 'q']:
            return choice
        else:
            print("Invalid choice. Please try again.")

def load_scores():
    leaders = {}
    if os.path.exists('leaderboard.txt'):
        try:
            with open('leaderboard.txt', 'r') as f:
                leaders = json.load(f)
        except (json.JSONDecodeError, IOError):
            print("Error reading leaderboard file. Starting with empty leaderboard.")
    return leaders
    
def save_score(score):
    name = input("Enter your name: ").strip()
    if not name:
        print("Name cannot be empty. Score not saved.")
        return
    
    leaders = load_scores()
    if name in leaders:
        leaders[name] += score
    else:
        leaders[name] = score
    
    try:
        with open('leaderboard.txt', 'w') as f:
            json.dump(leaders, f)
        print(f"Score saved for {name}.")
    except IOError:
        print("Error saving score to leaderboard.")

def display_leaderboard(leaders):
    if not leaders:
        print("\nNo scores in the leaderboard yet.")
        return
    
    print("\nLeaderboard:")
    print("Rank | Name           | Score")
    print("-----|----------------|------")
    
    sorted_leaders = sorted(leaders.items(), key=lambda item: item[1], reverse=True)
    for rank, (name, score) in enumerate(sorted_leaders, 1):
        print(f"{rank:4} | {name:14} | {score:5}")
