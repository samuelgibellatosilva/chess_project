
class ChessPosition:
    def __init__(self, x_coordinate, y_coordinate, colour):
        self.x_coordinate: int = x_coordinate
        self.y_coordinate: int = y_coordinate
        self.occupied: bool = False
        self.piece_placed = None
        self.colour: str = colour

    def place_piece_on_position(self,piece):
        if not self.occupied:
            self.piece_placed = piece
            self.occupied = True






