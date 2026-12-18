from chess_project.ClassChessPieces import *
from chess_project.ClassChessPieces import Pawn


class ChessPosition:
    def __init__(self, x_coordinate, y_coordinate, colour):
        self.x_coordinate: int = x_coordinate
        self.y_coordinate: int = y_coordinate
        self.chess_pieces = [
            [
            Rook(team="White", x_coordinate= str(0 + n * 7), y_coordinate="0"),
            Rook(team="Black", x_coordinate= str(0 + n * 7), y_coordinate="7")
            ],

            *[
            Knight(team="White", x_coordinate= str(1 + n * 5), y_coordinate="0"),
            Knight(team="Black", x_coordinate= str(1 + n * 5), y_coordinate="7")
            ],

            *[
            Bishop(team="White", x_coordinate= str(2 + n * 3), y_coordinate="0"),
            Bishop(team="Black", x_coordinate= str(2 + n * 3), y_coordinate="7")
            ],

            *[
            Queen(team="White", x_coordinate="3", y_coordinate="0"),
            Queen(team="Black", x_coordinate="4", y_coordinate="7")
            ],

            *[
            King(team="White", x_coordinate="4", y_coordinate="0"),
            King(team="Black", x_coordinate="5", y_coordinate="7")
            ],

            *[
            for n in range(8)
            Pawn(team="White", x_coordinate=str(n), y_coordinate="1")
            ],

            *[
            for n in range(8)
            Pawn(team="Black", x_coordinate="0", y_coordinate="6")
              ]]

    def is_occupied(self, x_coordinate, y_coordinate):
        for piece in self.chess_pieces:
            if (piece.x_coordinate == x_coordinate) and (piece.y_coordiante == y_coordinate):
                return True
        return False






