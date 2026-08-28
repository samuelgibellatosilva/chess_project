
from tkinter import *
from IPython.core import release
from PIL import Image, ImageTk
from abc import ABC, abstractmethod


def white_surrender():
    pass
def black_surrender():
    pass

def calculating_initial_x_coordinate(calibration_x_coordinate, interval_of_x, distance_between_each_piece, piece_number):
    initial_x_coordinate = (calibration_x_coordinate) + (interval_of_x * distance_between_each_piece * piece_number)
    return initial_x_coordinate

def Place_Image(image, width, length, canva, x_coordinate_place, y_coordinate_place):
    Picture = Image.open(image)
    Image_Resized = Picture.resize((width, length), Image.Resampling.LANCZOS)
    Image_To_Be_Placed = ImageTk.PhotoImage(Image_Resized)

    if not hasattr(canva, "images"):
        canva.images = []
    canva.images.append(Image_To_Be_Placed)
    return canva.create_image(x_coordinate_place, y_coordinate_place, image=Image_To_Be_Placed)

class ChessPiece(ABC):

    def __init__(self, canvas):
        self.canvas = canvas
        self.bottom_chess_border = 884
        self.top_chess_border = 91
        self.left_chess_border = 101
        self.right_chess_border = 894

class Pawn(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113

class Rook(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113

class Knight(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113

class Bishop(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113

class Queen(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113

class King(ChessPiece):
    def __init__(self, canvas):
        super().__init__(canvas)
        self.image_length = 113
        self.image_width = 113


class WhitePawn(Pawn):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_Pawn.png", self.image_width, self.image_length, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackPawn(Pawn):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_Pawn.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackRook(Rook):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_Rook.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)
        self.Show_Valid_Movements("Valid_Positions.png", canvas, self.starting_coordinate_x, self.starting_coordinate_y)


#    def Show_And_Bind(self.image, "<Button-1>", self.canvas, self.starting_coordinate_x, self.starting_coordinate_y):
#        Valid_Positions = Show_Valid_Movements("<Button-1>", self.canvas, self.starting_coordinate_x, self.starting_coordinate_y)
#        canvas.tag_bind(Valid_Positions, "<Button-1>", lambda event: Move_Piece(event, canvas, Chess_Piece, Valid_Positions))

    def Show_Valid_Movements(self, image, canva, x_coordinate_of_piece, y_coordinate_of_piece):
        picture = Image.open(image)
        image_resized = picture.resize((103, 103), Image.Resampling.LANCZOS)
        image_to_be_placed = ImageTk.PhotoImage(image_resized)
        if not hasattr(canva, "image"):
            canva.image = []
        canva.image.append(image_to_be_placed)
        a = 0
        b = 0
        c = 0
        d = 0
        while y_coordinate_of_piece + a * 101 < 884:
            canva.create_image(x_coordinate_of_piece, (y_coordinate_of_piece + 101*a), image=image_to_be_placed)
            a +=1
        while (y_coordinate_of_piece - b * 101) > 91:
            canva.create_image(x_coordinate_of_piece, (y_coordinate_of_piece - 101*b), image=image_to_be_placed)
            b +=1
        while (x_coordinate_of_piece - c * 102.5) > 91:
            canva.create_image(x_coordinate_of_piece - 102.5 *c, (y_coordinate_of_piece), image=image_to_be_placed)
            c +=1
        while (x_coordinate_of_piece + d * 102.5) < 880:
            canva.create_image(x_coordinate_of_piece + 102.5 *d, (y_coordinate_of_piece), image=image_to_be_placed)
            d +=1

    def Move_Piece(self, canva, Chess_Piece, Valid_Positions):
        canva.coords(Chess_Piece, canva.coords(Chess_Piece)[0], canva.coords(Chess_Piece)[1] - 113)
        canva.delete(Valid_Positions)


class WhiteRook(Rook):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_Rook.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackKnight(Knight):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_Knight.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class WhiteKnight(Knight):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_Knight.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class WhiteBishop(Bishop):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_Bishop.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackBishop(Bishop):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_Bishop.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class WhiteQueen(Queen):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_Queen.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackQueen(Queen):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_Queen.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class WhiteKing(King):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("White_King.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)

class BlackKing(King):
    def __init__(self, canvas, starting_coordinate_x, starting_coordinate_y):
        super().__init__(canvas)
        self.starting_coordinate_x = starting_coordinate_x
        self.starting_coordinate_y = starting_coordinate_y
        self.image = Place_Image("Black_King.png", self.image_length, self.image_width, canvas, self.starting_coordinate_x, self.starting_coordinate_y)


def main():

    window = Tk()
    window.geometry("1250x1000")

    window.title("Chess")

    icon = PhotoImage(file="Chess_Icon.png")
    window.iconphoto(True, icon)

    canvas = Canvas(window, width=1152, height=922)
    canvas.place(x=0, y=0)

    Place_Image("chess_board.png", 1152, 922, canvas, 576, 461)

    interval_of_x = 102.5
    interval_of_y = 101
    calibration_x_coordinate = 93
    calibration_y_coordinate = 90

    black_rook_row_number = 0
    black_pawn_row_number = 1
    white_pawn_row_number = 6
    white_rook_row_number = 7

    knight_column_number = 1
    bishop_column_number = 2
    queen_column_number = 3
    king_column_number = 4

    distance_between_each_rook = 7
    distance_between_each_knight = 5
    distance_between_each_bishop = 3


    for _ in range(0, 8):
        WhitePawn(canvas, (calibration_x_coordinate + (interval_of_x * _)), (calibration_y_coordinate + interval_of_y * white_pawn_row_number))
        BlackPawn(canvas, (calibration_x_coordinate + (interval_of_x * _)), (calibration_y_coordinate + interval_of_y * black_pawn_row_number))

    for _ in range (0,2):
        BlackRook(canvas, (calibration_x_coordinate + (interval_of_x * distance_between_each_rook * _)), (calibration_y_coordinate + (interval_of_y * black_rook_row_number)))
        WhiteRook(canvas, (calibration_x_coordinate + (interval_of_x * distance_between_each_rook * _)), (calibration_y_coordinate + (interval_of_y * white_rook_row_number)))

        BlackBishop(canvas, (calibration_x_coordinate + (bishop_column_number * interval_of_x + interval_of_x * distance_between_each_bishop * _)), (calibration_y_coordinate + (interval_of_y * black_rook_row_number)))
        WhiteBishop(canvas, (calibration_x_coordinate + (bishop_column_number * interval_of_x + interval_of_x * distance_between_each_bishop * _)), (calibration_y_coordinate + (interval_of_y * white_rook_row_number)))

        BlackKnight(canvas, (calibration_x_coordinate + (knight_column_number * interval_of_x + interval_of_x * distance_between_each_knight * _)), (calibration_y_coordinate + (interval_of_y * black_rook_row_number)))
        WhiteKnight(canvas, (calibration_x_coordinate + (knight_column_number * interval_of_x + interval_of_x * distance_between_each_knight * _)), (calibration_y_coordinate + (interval_of_y * white_rook_row_number)))

    WhiteQueen(canvas, (calibration_x_coordinate + (interval_of_x * queen_column_number)), (calibration_y_coordinate + (interval_of_y * white_rook_row_number)))
    WhiteKing(canvas, (calibration_x_coordinate + (interval_of_x * king_column_number)), (calibration_y_coordinate + (interval_of_y * white_rook_row_number)))
    BlackQueen(canvas, (calibration_x_coordinate + (interval_of_x * queen_column_number)), (calibration_y_coordinate + (interval_of_y * black_rook_row_number)))
    BlackKing(canvas, (calibration_x_coordinate + (interval_of_x * king_column_number)), (calibration_y_coordinate + (interval_of_y * black_rook_row_number)))


    surrender_button = Button(window,
                              text= "Surrender",
                              font= ("arial", 18),
                              fg='black',
                              bg='#5a2720',
                              bd= 0,
                              padx=1,
                              pady=1,
                              activeforeground="black",
                              activebackground="#5a2720")
    surrender_button.place(x=1055, y=800)

    label_of_when_it_is_whites_turn = Label(window,
                                            text="Its White Turn!",
                                            font= ("arial", 20),
                                            fg='black',
                                            bg='#5a2720',
                                            bd=5)
    label_of_when_it_is_whites_turn.place(x=1022.2, y=200)

    label_of_when_it_is_blacks_turn = Label(window,
                                            text="Its Black Turn!",
                                            font= ("arial", 20),
                                            fg='black',
                                            bg='#5a2720',
                                            bd=5)
    label_of_when_it_is_blacks_turn.place(x=1022.2, y=200)

    window.mainloop()

if __name__ == "__main__":
    main()