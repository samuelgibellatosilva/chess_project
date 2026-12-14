


class ChessPiece:
    def __init__(self, team, x_coordinate, y_coordinate):
        self.team: str = team
        self.x_coordinate: str = x_coordinate
        self.y_coordinate: str = y_coordinate


    @property
    def valid_moves(self):
        valid_moves = []
        n = 1
        while 0 <= (int(self.x_coordinate) + n) <= 7 and not ChessPosition.occupied:
            valid_x_coordinates = str(int(self.x_coordinate) + n)
            valid_moves.append(valid_x_coordinates + self.y_coordinate)
            n += 1
        return valid_moves

chess_piece = ChessPiece("White", "0", "0")
print(chess_piece.valid_moves)
chess_piece.x_coordinate = "4"
print(chess_piece.valid_moves)