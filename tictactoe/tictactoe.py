"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    myArray = board[0] + board[1] + board[2]
    xCount = myArray.count(X)
    oCount = myArray.count(O)
    if xCount == oCount:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                actions.append((i, j))
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    if board[action[0]][action[1]] != EMPTY:
        raise Exception("Invalid Move")     

    tempBoard = [row.copy() for row in board]
    tempBoard[action[0]][action[1]] = player(tempBoard)
    return tempBoard


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    utilityValue = utility(board)
    if utilityValue == 1:
        return X
    elif utilityValue == -1:
        return O
    else:
        return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    
    utilityValue = utility(board)
    if utilityValue == 1 or utilityValue == -1:
        return True
    
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """

    for p in ['X', 'O']:
        # Check rows, columns, and diagonals
        if any(all(board[r][c] == p for c in range(3)) for r in range(3)) or \
           any(all(board[r][c] == p for r in range(3)) for c in range(3)) or \
           all(board[i][i] == p for i in range(3)) or \
           all(board[i][2 - i] == p for i in range(3)):
            return 1 if p == X else -1

    return 0


def minimaxValue(board, isMaximizing):
    """
    Returns the minimax value of a given board recursively.
    """

    if terminal(board):
        return utility(board)

    if isMaximizing:
        value = -1
        for action in actions(board):
            value = max(value, minimaxValue(result(board, action), False))
    else:
        value = 1
        for action in actions(board):
            value = min(value, minimaxValue(result(board, action), True))

    return value

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    
    if terminal(board):
        return utility(board)
    
    if player(board) == X:    
        bestValue = -1
        bestAction = None
        for action in actions(board):
            value = minimaxValue(result(board, action), False)
            if value > bestValue:
                bestValue = value
                bestAction = action
    else:
        bestValue = 1
        bestAction = None
        for action in actions(board):
            value = minimaxValue(result(board, action), True)
            if value < bestValue:
                bestValue = value
                bestAction = action

    return bestAction
