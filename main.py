import random
from colorama import init, Fore, Style

init(autoreset=True)

def colored(cell):
    if cell == 'X':
        return Fore.RED + cell + Style.RESET_ALL
    elif cell == 'O':
        return Fore.BLUE + cell + Style.RESET_ALL
    else:
        return Fore.YELLOW + cell + Style.RESET_ALL

def display_board(board):
    print()
    print(' ' + colored(board[0]) + ' | ' + colored(board[1]) + ' | ' + colored(board[2]))
    print('---+---+---')
    print(' ' + colored(board[3]) + ' | ' + colored(board[4]) + ' | ' + colored(board[5]))
    print('---+---+---')
    print(' ' + colored(board[6]) + ' | ' + colored(board[7]) + ' | ' + colored(board[8]))
    print()

def player_choice():
    symbol = ''
    while symbol not in ['X', 'O']:
        symbol = input(Fore.GREEN + "Do you want to be X or O? " + Style.RESET_ALL).upper()
    if symbol == 'X':
        return 'X', 'O'
    else:
        return 'O', 'X'

def player_move(board, symbol):
    move = 0
    while move not in range(1, 10) or not board[move - 1].isdigit():
        try:
            move = int(input("Enter your move (1-9): "))
        except ValueError:
            continue
    board[move - 1] = symbol

def check_win(board, symbol):
    wins = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    return any(all(board[i] == symbol for i in combo) for combo in wins)

def board_full(board):
    return all(not cell.isdigit() for cell in board)

# --- Main Game ---
board = [str(i) for i in range(1, 10)]
player, computer = player_choice()

while True:
    display_board(board)
    player_move(board, player)

    if check_win(board, player):
        display_board(board)
        print(Fore.GREEN + "You win!")
        break

    if board_full(board):
        display_board(board)
        print(Fore.YELLOW + "It's a tie!")
        break

    # Computer move
    move = random.choice([i for i in range(9) if board[i].isdigit()])
    board[move] = computer

    if check_win(board, computer):
        display_board(board)
        print(Fore.RED + "Computer wins!")
        break
