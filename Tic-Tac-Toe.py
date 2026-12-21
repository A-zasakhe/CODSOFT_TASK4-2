# -*- coding: utf-8 -*-
"""
Created on Mon Dec 21 18:42:42 2026

@author: User
"""

"""Tic-Tac-Toe against an unbeatable AI (Minimax with alpha-beta pruning)."""


WINS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
        (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
HUMAN, AI = "X", "O"


def winner(board):
    for a, b, c in WINS:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def free_squares(board):
    return [i for i, mark in enumerate(board) if mark == " "]


def minimax(board, ai_turn, alpha=-100, beta=100):
    """Score a position: positive is good for the AI, negative for the human."""
    empty = free_squares(board)
    won = winner(board)
    if won:
        # Adding the empty squares makes the AI prefer quick wins and slow losses
        score = 1 + len(empty)
        return score if won == AI else -score
    if not empty:
        return 0  # draw

    best = -100 if ai_turn else 100
    for move in empty:
        board[move] = AI if ai_turn else HUMAN
        score = minimax(board, not ai_turn, alpha, beta)
        board[move] = " "  # undo the move
        if ai_turn:
            best = max(best, score)
            alpha = max(alpha, best)
        else:
            best = min(best, score)
            beta = min(beta, best)
        if beta <= alpha:
            break  # prune: this branch cannot change the result
    return best


def best_move(board):
    def value(move):
        board[move] = AI
        score = minimax(board, ai_turn=False)
        board[move] = " "
        return score

    return max(free_squares(board), key=value)


def show(board):
    cells = [mark if mark != " " else str(i + 1) for i, mark in enumerate(board)]
    print()
    for row in range(0, 9, 3):
        print(" " + " | ".join(cells[row:row + 3]))
        if row < 6:
            print("---+---+---")
    print()


def human_move(board):
    while True:
        answer = input("Your move (1-9): ").strip()
        if answer in [str(i + 1) for i in free_squares(board)]:
            return int(answer) - 1
        print("Pick the number of an empty square.")


def play():
    board = [" "] * 9
    human_turn = input("Do you want to go first? (y/n): ").strip().lower() != "n"
    print("You are X, the AI is O.")

    while not winner(board) and free_squares(board):
        if human_turn:
            show(board)
            board[human_move(board)] = HUMAN
        else:
            move = best_move(board)
            board[move] = AI
            print(f"AI chooses {move + 1}")
        human_turn = not human_turn

    show(board)
    result = winner(board)
    print("You win!" if result == HUMAN else "AI wins!" if result == AI else "It's a draw!")


if __name__ == "__main__":
    play()