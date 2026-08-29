import numpy as np
from sentry_sdk import continue_trace




def check_if_movement_is_allowed(chess_piece, piece_starting_x_coordinate, piece_starting_y_coordinate, team):

    def check_if_king_is_in_check():
        pass

    def find_all_possible_moves_from_movement_pattern_of_piece():

        if chess_piece == "Pawn":
            if team == "Black":
                pawn_movement_basic_logic(direction = +1)

            if team == "White":
                pawn_movement_basic_logic(direction = -1)

        elif chess_piece == "Knight":
            pass

        elif chess_piece == "Bishop":
            bishop_movement_basic_logic()

        elif chess_piece == "Rook":
            rook_movement_basic_logic()

        elif chess_piece == "Queen":
            rook_movement_basic_logic()
            bishop_movement_basic_logic()

        elif chess_piece == "King":
            king_movement_basic_logic()

    # GGS 2026-08-29
    # all this methods should be at the class itself, ex Knight.movement_basic_logic(), if you need the board position this will be parameters that the 
    # Knight.movement_basic_logic(...) if necessary, the BOARD DOES NOT KNOW HOW A PIECE MOVE.
    # The boards know that in this position there is a piece, you call the piece to let you know if can move or not.
    
    def rook_movement_basic_logic():
        for i in range(78):
            board_position = f"{i:02d}"
            if int(board_position[1]) == piece_starting_x_coordinate:
                allowed_moves.append(board_position)
            if int(board_position[0]) == piece_starting_y_coordinate:
                allowed_moves.append(board_position)

    def bishop_movement_basic_logic():
        for i in range(78):
            board_position = f"{i:02d}"
            for n in range(-7, 8):
                if (int(board_position[1]) == int(piece_starting_x_coordinate) + n) and (int(board_position[0]) == int(piece_starting_y_coordinate) + n):
                    allowed_moves.append(board_position)
                if (board_position[1] == int(piece_starting_x_coordinate) - n) and (int(board_position[0]) == int(piece_starting_y_coordinate) + n):
                    allowed_moves.append(board_position)

    def pawn_movement_basic_logic(direction):
        allowed_moves.append(str(int(piece_starting_y_coordinate) + direction) + (str(int(piece_starting_x_coordinate))))

    def king_movement_basic_logic():
        allowed_directions = np.array(np.meshgrid([-1, 0, 1], [-1, 0, 1])).T.reshape(-1, 2)
        allowed_coordinates = (piece_starting_x_coordinate, piece_starting_y_coordinate) + allowed_directions
        for coordinate in allowed_coordinates:
            allowed_moves.append(str(coordinate[0]) + str(coordinate[1]))

    def remove_moves_that_are_outside_the_border():
        for moves in allowed_moves[:]:
            if int(moves[0]) > 7 or int(moves[0]) < 0 or int(moves[1]) > 7 or int(moves[1]) < 0:
                allowed_moves.remove(moves)

    def remove_moves_that_cause_friendly_fire():
        for moves in allowed_moves[:]:
            if str((Chess_Board.chess_pieces_definitions.get(Chess_Board.board[int(moves[0])][int(moves[1])])))[:5] == team:
                allowed_moves.remove(moves)

    def remove_moves_that_are_illegal():
        n = 1
        if chess_piece != "Knight":
            for _ in range (8):
                testing_y_axis = int(piece_starting_x_coordinate) + _
                testing_x_axis = int(piece_starting_y_coordinate)
                if testing_y_axis < 8:
                    if Chess_Board.board[testing_y_axis][testing_x_axis] != 0:
                        for num in range(8):
                            if (str(testing_y_axis + num) + str(testing_x_axis)) in allowed_moves:
                                allowed_moves.remove(str(testing_y_axis + num) + str(testing_x_axis))


                testing_y_axis = int(piece_starting_x_coordinate) - _
                testing_x_axis = int(piece_starting_y_coordinate)
                if testing_y_axis > 0:
                    if Chess_Board.board[testing_y_axis][testing_x_axis] != 0:
                        for num in range(8):
                            if (str(testing_y_axis - num) + str(testing_x_axis)) in allowed_moves:
                                allowed_moves.remove(str(testing_y_axis) + str(testing_x_axis - num))



                testing_y_axis = int(piece_starting_x_coordinate)
                testing_x_axis = int(piece_starting_y_coordinate) + _
                if testing_x_axis < 8:
                    if Chess_Board.board[testing_y_axis][testing_x_axis] != 0:
                        for num in range(8):
                            if (str(testing_y_axis) + str(testing_x_axis + num)) in allowed_moves:
                                allowed_moves.remove(str(testing_y_axis) + str(testing_x_axis + num))

                testing_y_axis = int(piece_starting_x_coordinate)
                testing_x_axis = int(piece_starting_y_coordinate) - _
                if testing_x_axis > 0:
                    if Chess_Board.board[testing_y_axis][testing_x_axis] != 0:
                        for num in range(8):
                            if (str(testing_y_axis) + str(testing_x_axis + num)) in allowed_moves:
                                allowed_moves.remove(str(testing_y_axis) + str(testing_x_axis + num))


    allowed_moves = []
    check_if_king_is_in_check()
    find_all_possible_moves_from_movement_pattern_of_piece()
    remove_moves_that_are_outside_the_border()
    #remove_moves_that_are_illegal()
    remove_moves_that_cause_friendly_fire()
    return allowed_moves

def move_piece_to_desired_position(x_coordinate_of_new_chess_piece_position, y_coordinate_of_new_chess_piece_position, x_coordinate_of_current_chess_piece_position, y_coordinate_of_current_chess_piece_position, ):
    Chess_Board.board[x_coordinate_of_new_chess_piece_position][y_coordinate_of_new_chess_piece_position] = Chess_Board.board[x_coordinate_of_current_chess_piece_position][y_coordinate_of_current_chess_piece_position]
    Chess_Board.board[x_coordinate_of_current_chess_piece_position][y_coordinate_of_current_chess_piece_position] = 0


class ChessBoard:
    def __init__(self):


         self.board = np.array([[-2, -3, -4, -5, -6, -4, -3, -2],
                                [ 0, -1, -1, -1, -1, -1, -1, -1],
                                [ 0,  0,  0,  0,  0,  0,  0,  0],
                                [ 0,  0,  0,  0,  0,  0,  0,  0],
                                [ 0,  0,  0,  0,  0,  0,  0,  0],
                                [ 0,  0,  0,  0,  0,  0,  0,  0],
                                [+1, +1, +1, +1, +1, +1, +1, +1],
                                [+2, +3, +4, +5, +6, +4, +3, +2]])

#         ([[00, 01, 02, 03, 04, 05, 06, 07],
#           [10, 11, 12, 13, 14, 15, 16, 17],
#           [0, 0, 0, 0, 0, 0, 0, 0],
#           [0, 0, 0, 0, 0, 0, 0, 0],
#           [0, 0, 0, 0, 0, 0, 0, 0],
#           [0, 0, 0, 0, 0, 0, 0, 0],
#           [+1, +1, +1, +1, +1, +1, +1, +1],
#           [70, 71, 72, 73, 74, 75, 76, 77]])
         self.chess_pieces = ["White_Pawn", "White_Rook", "White_Knight", "White_Bishop", "White_Queen", "White_King",
                              "Black_Pawn", "Black_Rook", "Black_Knight", "Black_Bishop", "Black_Queen", "Black_King"]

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




# GGS 2026-08-29
# Before there were Knight class, then Knight_White and Knigh_Black, this still a valid concept, is not what I would do but still ok
# the difference between the classes are the image, and maybe which direction they can progress like or Pawn. Up to you have have something at the constructor of Pawn
# or have Pawn and Black and White Pawn inherting from Pawn, the movement in my opnion should stay in the Pawn class.


# So within [][], its [y][x] essentially and it begins with [0][0]

Chess_Board = ChessBoard()
running = True
while running:
    chosen_position = input("Choose a position")
    y_coordinate = int(chosen_position[0])
    x_coordinate = int(chosen_position[1])
    chosen_piece = str(Chess_Board.chess_pieces_definitions.get(Chess_Board.board[y_coordinate][x_coordinate]))
    team = chosen_piece[:5]
    piece_type = chosen_piece[6:]
    print(team)
    print(piece_type)
    if chosen_piece == "Empty":
        print("That position is empty")
        continue
    else:
        print(f"Your chosen piece is {Chess_Board.chess_pieces_definitions.get(Chess_Board.board[y_coordinate][x_coordinate])}")
        desired_position = input("Choose a position to move")
    print(check_if_movement_is_allowed(piece_type, y_coordinate, x_coordinate, team))
    allowed_positions = check_if_movement_is_allowed(piece_type, y_coordinate, x_coordinate, team)





