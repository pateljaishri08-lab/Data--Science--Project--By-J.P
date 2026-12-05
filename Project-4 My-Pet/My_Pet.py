from tkinter import Tk, Canvas, Button, Frame

win = Tk()
win.title("My Pet Animation")
win.geometry("500x550")
win.resizable(False, False)

c = Canvas(win, width=500, height=430,
           bg="black", highlightthickness=0)
c.pack()

# Body
c.body_color = "gold"

body = c.create_oval(
    85, 40, 415, 370,
    outline=c.body_color,
    fill=c.body_color
)

# Feet
foot = c.create_oval(
    115, 335, 185, 405,
    fill=c.body_color, outline=""
)

foot2 = c.create_oval(
    315, 335, 385, 405,
    fill=c.body_color, outline=""
)

# Eyes
eye_left = c.create_oval(
    175, 130, 225, 180,
    fill="white"
)

eye_right = c.create_oval(
    275, 130, 325, 180,
    fill="white"
)

# Pupils
pupil_left = c.create_oval(
    190, 145, 210, 165,
    fill="black"
)

pupil_right = c.create_oval(
    290, 145, 310, 165,
    fill="black"
)

# Eyebrows
brow_left = c.create_line(
    175, 115, 220, 115,
    fill="black", width=5
)

brow_right = c.create_line(
    280, 115, 325, 115,
    fill="black", width=5
)

# Mouth
mouth = c.create_arc(
    210, 200, 290, 270,
    start=200, extent=140,
    style="arc", outline="black", width=5
)


# Normal Expression
def normal():
    c.coords(eye_left, 175, 130, 225, 180)
    c.coords(eye_right, 275, 130, 325, 180)

    c.coords(pupil_left, 190, 145, 210, 165)
    c.coords(pupil_right, 290, 145, 310, 165)

    c.coords(brow_left, 175, 115, 220, 115)
    c.coords(brow_right, 280, 115, 325, 115)

    c.coords(mouth, 210, 200, 290, 270)
    c.itemconfig(mouth, start=200, extent=140)


# Smile
def smile():
    normal()
    c.coords(mouth, 210, 190, 290, 270)
    c.itemconfig(mouth, start=200, extent=140)


# Sadness
def sadness():
    normal()

    c.coords(brow_left, 175, 125, 220, 105)
    c.coords(brow_right, 280, 105, 325, 125)

    c.coords(mouth, 210, 235, 290, 300)
    c.itemconfig(mouth, start=20, extent=140)


# Worried
def worry():
    normal()

    c.coords(brow_left, 175, 100, 220, 125)
    c.coords(brow_right, 280, 125, 325, 100)

    c.coords(mouth, 225, 225, 275, 270)
    c.itemconfig(mouth, start=20, extent=140)


# Angry
def angry():
    normal()

    c.coords(brow_left, 170, 130, 225, 105)
    c.coords(brow_right, 275, 105, 330, 130)

    c.coords(mouth, 215, 245, 285, 265)
    c.itemconfig(mouth, start=180, extent=180)


# Sleepy
def sleepy():
    normal()

    c.coords(eye_left, 175, 150, 225, 165)
    c.coords(eye_right, 275, 150, 325, 165)

    c.coords(pupil_left, 190, 150, 210, 160)
    c.coords(pupil_right, 290, 150, 310, 160)

    c.coords(mouth, 225, 220, 275, 250)
    c.itemconfig(mouth, start=200, extent=140)


# Surprised
def surprised():
    normal()

    c.coords(eye_left, 175, 115, 225, 185)
    c.coords(eye_right, 275, 115, 325, 185)

    c.coords(pupil_left, 190, 135, 210, 155)
    c.coords(pupil_right, 290, 135, 310, 155)

    c.coords(mouth, 225, 220, 275, 280)
    c.itemconfig(mouth, start=0, extent=360)


# Wink
def wink():
    normal()

    c.coords(eye_left, 175, 150, 225, 160)
    c.coords(pupil_left, 190, 150, 210, 155)


# Buttons
frame = Frame(win, bg="black")
frame.pack(pady=10)

Button(frame, text="Normal", command=normal,
       width=10).grid(row=0, column=0, padx=3, pady=5)

Button(frame, text="Smile", command=smile,
       width=10).grid(row=0, column=1, padx=3, pady=5)

Button(frame, text="Sad", command=sadness,
       width=10).grid(row=0, column=2, padx=3, pady=5)

Button(frame, text="Worry", command=worry,
       width=10).grid(row=1, column=0, padx=3, pady=5)

Button(frame, text="Angry", command=angry,
       width=10).grid(row=1, column=1, padx=3, pady=5)

Button(frame, text="Sleepy", command=sleepy,
       width=10).grid(row=1, column=2, padx=3, pady=5)

Button(frame, text="Surprised", command=surprised,
       width=10).grid(row=2, column=0, padx=3, pady=5)

Button(frame, text="Wink", command=wink,
       width=10).grid(row=2, column=1, padx=3, pady=5)

Button(frame, text="Exit", command=win.destroy,
       width=10).grid(row=2, column=2, padx=3, pady=5)

win.mainloop()