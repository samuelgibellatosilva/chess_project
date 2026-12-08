
def Create_Pieces():
    White_Pawn = Pawn()

class ChessPiece:
    def __init__(self, team, x_coordinate, y_coordinate, image):
        self.team: str = team
        self.x_coordinate: str = x_coordinate
        self.y_coordinate: str = y_coordinate
        self.valid_moves = []
        self.image = image

class Pawn(ChessPiece):
    def add_valid_moves(self):
        pass

class Rook(ChessPiece):
    def add_valid_moves(self):
        for n in range (8):
            valid_x_coordinate = n


    #You can add numbers from 1-8 with the same x_coordinate
    #You can add numbers from 1-8 with the same y_coordinate

class Knight(ChessPiece):
    def add_valid_moves(self):
        pass

class Bishop(ChessPiece):
    def add_valid_moves(self):
        pass

class Queen(ChessPiece):
    def add_valid_moves(self):
        pass

class King(ChessPiece):
    def add_valid_moves(self):
        pass

