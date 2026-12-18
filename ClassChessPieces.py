import numpy as np
from ClassChessBoard import *


class ChessPiece:
    def __init__(self, team, x_coordinate, y_coordinate):
        self.team: str = team
        self.x_coordinate: str = x_coordinate
        self.y_coordinate: str = y_coordinate
        self.valid_moves = []
        self.image = None

    def add_image(self, white_image, black_image):
        if self.team == "White":
            self.image = white_image
        else:
            self.image = black_image

    def add_valid_pawn_moves(self, direction):
        pass

    def add_valid_rook_moves(self, direction):
        def add_valid_rook_moves_x_coordinate():
            n = 0
            while 0 <= (int(self.x_coordinate) + n) <= 8:                                                               # and not ChessPosition.occupied:
                valid_x_coordinates = str(int(self.x_coordinate) + n)
                self.valid_moves.append(valid_x_coordinates + self.y_coordinate)
                n += direction

        def add_valid_rook_moves_y_coordinate():
            n = 0
            while 0 <= (int(self.y_coordinate) + n) <= 8:                                                               # and not ChessPosition.occupied:
                valid_y_coordinates = str(int(self.y_coordinate) + n)
                self.valid_moves.append(self.x_coordinate + valid_y_coordinates)
                n += direction
        self.valid_moves = []
        add_valid_rook_moves_y_coordinate()
        add_valid_rook_moves_x_coordinate()

    def add_valid_knight_moves(self):
        knight_allowed_directions = np.array(np.meshgrid([-2, -1, 1, 2], [-2, -1, 1, 2])).T.reshape(-1, 2)
        allowed_coordinates = (self.x_coordinate, self.y_coordinate) + knight_allowed_directions
        for coordinate in allowed_coordinates:
            if abs(coordinate[0]) != abs(coordinate[1]):
                self.valid_moves.append(str(coordinate[0]) + str(coordinate[1]))                                        # Need to add logic if current position is occupied

    def add_valid_bishop_moves(self):
        pass

    def add_valid_king_moves(self):
        king_allowed_directions = np.array(np.meshgrid([-1, 0, 1], [-1, 0, 1])).T.reshape(-1, 2)
        allowed_coordinates = (self.x_coordinate, self.y_coordinate) + king_allowed_directions
        for coordinate in allowed_coordinates:
            self.valid_moves.append(str(coordinate[0]) + str(coordinate[1]))
        self.valid_moves.remove("00")                                                                                    # Need to add logic if current position is occupied

    def remove_moves_outside_borders(self):
        for coordinate in self.valid_moves:
            x_coordinate = int(coordinate[0])
            y_coordinate = int(coordinate[1])
            if x_coordinate > 9 or x_coordinate < 0:
                self.valid_moves.remove(coordinate)
            if y_coordinate > 9 or y_coordinate < 0:
                self.valid_moves.remove(coordinate)

class Pawn(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_Pawn.png", "Figures/Black_Pawn.png",)
        self.add_valid_pawn_moves()
        self.remove_moves_outside_borders()


class Rook(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_Rook.png", "Figures/Black_Rook.png")
        self.add_valid_rook_moves(1)
        self.add_valid_rook_moves(-1)
        self.remove_moves_outside_borders()

class Knight(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_Knight.png", "Figures/Black_Knight.png")
        self.add_valid_knight_moves()
        self.remove_moves_outside_borders()

class Bishop(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_Bishop.png", "Figures/Black_Bishop.png")
        self.add_valid_bishop_moves()
        self.remove_moves_outside_borders()

class Queen(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_Queen.png", "Figures/Black_Queen.png")
        self.remove_moves_outside_borders()

class King(ChessPiece):
    def __init__(self, team, x_coordinate, y_coordinate):
        super().__init__(team, x_coordinate, y_coordinate)
        self.add_image("Figures/White_King.png", "Figures/Black_King.png")
        self.add_valid_king_moves()
        self.remove_moves_outside_borders()
