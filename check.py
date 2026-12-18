


class ChessPiece:
    def __init__(self, team, x_coordinate, y_coordinate):
        self.team: str = team
        self.x_coordinate: str = x_coordinate
        self.y_coordinate: str = y_coordinate
        self._valid_moves = []

    def method(self, chessposition):
        self._valid_moves = []
        n = 1
        while 0 <= (int(self.x_coordinate) + n) <= 7 and not chessposition.check_if_chess_piece_occupied(self):
            valid_x_coordinates = str(int(self.x_coordinate) + n)
            self._valid_moves.append(valid_x_coordinates + self.y_coordinate)
            n += 1
        return self._valid_moves


class ChessBoard:

    chess_pieces = [Rook(White, 1, 0)]

    def is_occupied(self, x_coordinate, y_coordinate):
        for piece in chess_pieces:
            if(piece.x_coordinate == x_coordinate) and (piece.y_coordinate == y_coordinate):
                return True
        return False



