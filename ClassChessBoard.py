import numpy as np

def transform_numbers_to_coordinates(number):
    coordinate = f"{number:02d}"
    x_coordinate = coordinate[0]
    y_coordinate = coordinate[1]
    return x_coordinate, y_coordinate

def get_occupied_positions():
    occupied_positions = []
    for Chess_Piece in Chess_Pieces:
        occupied_positions.append(Chess_Piece.x_coordinate + Chess_Piece.y_coordinate)
    return occupied_positions





class ChessBoard:
    def __init__(self):

                                                                                  # This is how numpy records each space:
         self.board = np.array([[-2, -3, -4, -5, -6, -4, -3, -2],                 #  [00, 01, 02, 03, 04, 05, 06, 07]
                                [ 0, -1, -1, -1, -1, -1, -1, -1],                 #  [10, 11, 12, 13, 14, 15, 16, 17]
                                [ 0,  0,  0,  0,  0,  0,  0,  0],                 #  [20, 21, 22, 23, 24, 25, 26, 27]
                                [ 0,  0,  0,  0,  0,  0,  0,  0],                 #  [30, 31, 32, 33, 34, 35, 36, 37]
                                [ 0,  0,  0,  0,  0,  0,  0,  0],                 #  [40, 41, 42, 43, 44, 44, 46, 47]
                                [ 0,  0,  0,  0,  0,  0,  0,  0],                 #  [50, 51, 52, 53, 54, 55, 56, 57]
                                [+1, +1, +1, +1, +1, +1, +1, +1],                 #  [60, 61, 62, 63, 64, 65, 66, 67]
                                [+2, +3, +4, +5, +6, +4, +3, +2]])                #  [70, 71, 72, 73, 74, 75, 76, 77]

         self.chess_pieces_definitions = {
              1:"White_Pawn",
              2:"White_Rook",
              3:"White_Knight",
              4:"White_Bishop",
              5:"White_Queen",
              6:"White_King",
              0:"Empty",
             -1:"Black_Pawn",
             -2:"Black_Rook",
             -3:"Black_Knight",
             -4:"Black_Bishop",
             -5:"Black_Queen",
             -6:"Black_King",
        }

class ChessPiece:

    def __init__(self, x_coordinate: str, y_coordinate :str, team: str):
        self.x_coordinate = x_coordinate
        self.y_coordinate = y_coordinate
        self.team = team
        self.allowed_positions = []
        self.number_of_moves = 0
        self.check_if_king_is_checked()
        self.remove_positions_outside_board()
        self.remove_friendly_fire_positions()
        self.remove_moves_blocked_by_pieces()


    def move(self, desired_position):
        if desired_position in self.allowed_positions:
            new_x_coordinate = desired_position[0]
            new_y_coordinate = desired_position[1]
            self.x_coordinate = new_x_coordinate
            self.y_coordinate = new_y_coordinate
            self.number_of_moves += 1 

    def remove_positions_outside_board(self):
        for position in self.allowed_positions.copy():
            if int(position[1]) > 7:
                self.allowed_positions.remove(position)

    def remove_friendly_fire_positions(self):
        occupied_position = []
        for piece in Chess_Pieces:
            if piece.team == self.team:
                x_coordinate = piece.x_coordinate
                y_coordinate = piece.y_coordinate
                occupied_position.append(x_coordinate + y_coordinate)
        self.allowed_positions = list(set(self.allowed_positions) - set(occupied_position))
        return self.allowed_positions

    def remove_moves_blocked_by_pieces(self):
        ####### Look towards the right
        for  piece in Chess_Pieces:
            for n in range (8):
                if (str(int(self.x_coordinate) + n), self.y_coordinate) == (piece.x_coordinate, piece.y_coordinate):
                    for n in range (1,8):
                        try:
                            self.allowed_positions.remove(str(int(piece.x_coordinate) + n) + piece.y_coordinate)
                        except ValueError:
                            pass
        ####### Look towards the left
        ####### Look up
        ####### Look down



    def pawn_logic(self):

        def pawn_allowed_moves(num: int):
            new_y_coordinate = str(int(self.y_coordinate) + num)
            self.allowed_positions.append(self.x_coordinate + new_y_coordinate)

        if self.team == "white":
            pawn_allowed_moves(-1)
            if self.number_of_moves == 0:
                pawn_allowed_moves(-2)
        elif self.team == "black":
            pawn_allowed_moves(+1)
            if self.number_of_moves == 0:
                pawn_allowed_moves(+2)

    def rook_logic(self):
        for number in range (78):
            x_coordinate, y_coordinate = transform_numbers_to_coordinates(number)
            if x_coordinate == self.x_coordinate:
                self.allowed_positions.append(x_coordinate + y_coordinate)
            if y_coordinate == self.y_coordinate:
                self.allowed_positions.append(x_coordinate + y_coordinate)

    def knight_logic(self):
        allowed_directions = np.array([[x, y] for x in [-1, 1] for y in [-2, 2] + [[x, y] for x in [-2, 2] for y in [-1, 1]]])
        allowed_coordinates = (int(self.x_coordinate), int(self.y_coordinate)) + allowed_directions
        for coordinate in allowed_coordinates.copy():
            allowed_x_coordinate = (str(coordinate))[0]
            allowed_y_coordinate = (str(coordinate))[1]
            self.allowed_positions.append(allowed_x_coordinate + allowed_y_coordinate)

    def bishop_logic(self):
        for number in range (78):
            x_coordinate, y_coordinate = transform_numbers_to_coordinates(number)
            if (int(y_coordinate) - int(self.y_coordinate)) / (int(x_coordinate) - int(self.x_coordinate)) == 1:
                self.allowed_positions.append(x_coordinate + y_coordinate)

    def queen_logic(self):
        self.bishop_logic()
        self.rook_logic()

    def king_logic(self):
        allowed_directions = np.array(np.meshgrid([-1, 0, 1], [-1, 0, 1])).T.reshape(-1, 2)
        allowed_coordinates = (int(self.x_coordinate), int(self.y_coordinate) + allowed_directions)
        for coordinate in allowed_coordinates.copy():
            x_coordinate = str(coordinate[0])
            y_coordinate = str(coordinate[1])
            self.allowed_positions.append(x_coordinate + y_coordinate)

class Pawn(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.pawn_logic()

class Rook(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.rook_logic()

class Knight(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.knight_logic()

class Bishop(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.bishop_logic()

class Queen(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.queen_logic()

class King(ChessPiece):
    def __init__(self, x_coordinate, y_coordinate, team):
        super().__init__(x_coordinate, y_coordinate, team)
        self.king_logic()

#x,y,team

Chess_Board = ChessBoard()
Chess_Pieces = (
[Pawn(x_coordinate = str(x), y_coordinate = str(6), team = "white") for x in range (9)] +
[Pawn(x_coordinate= str(x), y_coordinate= str(1), team = "black") for x in range (9)] +
[Rook(x_coordinate= str(0 + x * 7), y_coordinate= str(7), team = "white") for x in range(1)] +
[Knight(x_coordinate= str(1 + x * 5), y_coordinate= str(7), team = "white") for x in range(1)] +
[Bishop(x_coordinate= str(2 + x * 3), y_coordinate= str(7), team = "white") for x in range(1)] +
[Queen(x_coordinate= str(3), y_coordinate= str(7), team = "white")] +
[King(x_coordinate= str(4), y_coordinate= str(7), team = "white")] +
[Rook(x_coordinate= str(0 + x * 7), y_coordinate= str(0), team = "black") for x in range(1)] +
[Knight(x_coordinate= str(1 + x * 5), y_coordinate= str(0), team = "black") for x in range(1)] +
[Bishop(x_coordinate= str(2 + x * 3), y_coordinate= str(0), team = "black") for x in range(1)] +
[Queen(x_coordinate= str(3), y_coordinate= str(0), team = "black")] +
[King(x_coordinate= str(4), y_coordinate= str(0), team = "black")]
)