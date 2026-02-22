# Define the board as a list of empty spaces
board = [' ' for x in range(9)]

# Function to print the current state of the board
def print_board():
    row1 = '| {} | {} | {} |'.format(board[0], board[1], board[2])
    row2 = '| {} | {} | {} |'.format(board[3], board[4], board[5])
    row3 = '| {} | {} | {} |'.format(board[6], board[7], board[8])
    print()
    print(row1)
    print(row2)
    print(row3)
    print()

# Function to check if a player has won
def check_win(player):
    # Check horizontal wins
    if board[0] == board[1] == board[2] == player:
        return True
    if board[3] == board[4] == board[5] == player:
        return True
    if board[6] == board[7] == board[8] == player:
        return True

    # Check vertical wins
    if board[0] == board[3] == board[6] == player:
        return True
    if board[1] == board[4] == board[7] == player:
        return True
    if board[2] == board[5] == board[8] == player:
        return True

    # Check diagonal wins
    if board[0] == board[4] == board[8] == player:
        return True
    if board[2] == board[4] == board[6] == player:
        return True

    # No win
    return False

# Function to check if the board is full
def check_tie():
    if ' ' not in board:
        return True
    return False

# Main game loop
while True:
    # Print the board
    print_board()

    # Get player X input
    choice = input("Player X, choose your move (1-9): ")
    choice = int(choice) - 1

    # Check if the spot is empty
    if board[choice] == ' ':
        board[choice] = 'X'
    else:
        print("Sorry, that spot is already taken!")
        continue

    # Check for X win
    if check_win('X'):
        print_board()
        print("Congratulations! Player X wins!")
        break

    # Check for tie
    if check_tie():
        print_board()
        print("It's a tie!")
        break

    # Get player O input
    choice = input("Player O, choose your move (1-9): ")
    choice = int(choice) - 1

    # Check if the spot is empty
    if board[choice] == ' ':
        board[choice] = 'O'
    else:
        print("Sorry, that spot is already taken!")
        continue

    # Check for O win
    if check_win('O'):
        print_board()
        print("Congratulations! Player O wins!")
        break