
from tkinter import *
from PIL import Image, ImageTk


def white_surrender():
    pass
def black_surrender():
    pass


def Place_Image(image, width, length, canva, x_coordinate_place, y_coordinate_place):
    Picture = Image.open(image)
    Image_Resized = Picture.resize((width, length), Image.Resampling.LANCZOS)
    Image_To_Be_Placed = ImageTk.PhotoImage(Image_Resized)



def main():

    window = Tk()
    window.geometry("1250x1000")

    window.title("Chess")

    icon = PhotoImage(file="Chess_Icon.png")
    window.iconphoto(True, icon)

    canvas = Canvas(window, width=1152, height=922)
    canvas.place(x=0, y=0)

    Place_Image("chess_board.png", 1152, 922, canvas, 576, 461)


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