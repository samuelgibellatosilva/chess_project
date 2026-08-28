import numpy as np


piece_starting_y_coordinate = 0
piece_starting_x_coordinate = 2
allowed_moves = []
for i in range(78):
    board_position = f"{i:02d}"
    for n in range(-7, 8):
        if (int(board_position[1]) == int(piece_starting_x_coordinate) + n) and (
                int(board_position[0]) == int(piece_starting_y_coordinate) + n):
            allowed_moves.append(board_position)
        if (int(board_position[1]) == int(piece_starting_x_coordinate) - n) and (
                int(board_position[0]) == int(piece_starting_y_coordinate) + n):
            allowed_moves.append(board_position)
print(allowed_moves)
