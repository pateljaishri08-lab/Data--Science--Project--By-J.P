from itertools import cycle
from random import randrange
from tkinter import Canvas, Tk, messagebox, font

# Canvas dimensions
canvas_width = 850
canvas_height = 500

root = Tk()
root.title("Egg Catcher Game")

c = Canvas(
    root,
    width=canvas_width,
    height=canvas_height,
    background="sky blue"
)

# Ground and sun
c.create_rectangle(
    -5, canvas_height - 100,
    canvas_width + 5, canvas_height + 5,
    fill="sea green",
    width=0
)

c.create_oval(
    -80, -80, 120, 120,
    fill="orange",
    width=0
)

c.pack()

# Egg settings
color_cycle = cycle([
    "light blue",
    "light green",
    "light pink",
    "light yellow",
    "light cyan"
])

egg_width = 45
egg_height = 55
egg_score = 10
egg_speed = 500
egg_interval = 4000

difficulty = 0.95

# Catcher settings
catcher_color = "blue"
catcher_width = 100
catcher_height = 100

catcher_startx = canvas_width / 2 - catcher_width / 2
catcher_starty = canvas_height - catcher_height - 20

catcher_startx1 = catcher_startx + catcher_width
catcher_starty1 = catcher_starty + catcher_height

catcher = c.create_arc(
    catcher_startx,
    catcher_starty,
    catcher_startx1,
    catcher_starty1,
    start=200,
    extent=140,
    style="arc",
    outline=catcher_color,
    width=3
)

# Game font
game_font = font.nametofont("TkFixedFont")
game_font.config(size=18)

# Score
score = 0

score_text = c.create_text(
    10, 10,
    anchor="nw",
    font=game_font,
    fill="darkblue",
    text="Score: " + str(score)
)

# Lives
lives_remaining = 3

lives_text = c.create_text(
    canvas_width - 10,
    10,
    anchor="ne",
    font=game_font,
    fill="darkblue",
    text="Lives: " + str(lives_remaining)
)

eggs = []


# Create eggs
def create_eggs():
    x = randrange(10, 830)
    y = 40

    new_egg = c.create_oval(
        x, y,
        x + egg_width,
        y + egg_height,
        fill=next(color_cycle),
        width=0
    )

    eggs.append(new_egg)

    root.after(egg_interval, create_eggs)


# Move eggs down
def move_eggs():
    for egg in eggs:
        (egg_x, egg_y, egg_x1, egg_y1) = c.coords(egg)

        c.move(egg, 0, 10)

        if egg_y1 > canvas_height:
            egg_dropped(egg)

    root.after(egg_speed, move_eggs)


# Egg dropped
def egg_dropped(egg):
    eggs.remove(egg)
    c.delete(egg)

    lose_a_life()

    if lives_remaining == 0:
        messagebox.showinfo(
            "Game Over!",
            "Final Score: " + str(score)
        )
        root.destroy()


# Lose a life
def lose_a_life():
    global lives_remaining

    lives_remaining = lives_remaining - 1

    c.itemconfigure(
        lives_text,
        text="Lives: " + str(lives_remaining)
    )


# Catch eggs
def catch():
    (catcher_x, catcher_y, catcher_x1, catcher_y1) = c.coords(catcher)

    for egg in eggs:
        (egg_x, egg_y, egg_x1, egg_y1) = c.coords(egg)

        if (
            catcher_x < egg_x
            and catcher_x1 > egg_x1
            and catcher_y1 - egg_y1 < 35
        ):
            eggs.remove(egg)
            c.delete(egg)

            increase_score(egg_score)

    root.after(100, catch)


# Increase score
def increase_score(points):
    global score, egg_speed, egg_interval

    score = score + points

    egg_speed = int(egg_speed * difficulty)
    egg_interval = int(egg_interval * difficulty)

    c.itemconfigure(
        score_text,
        text="Score: " + str(score)
    )


# Move catcher left
def move_left(event):
    (x, y, x1, y1) = c.coords(catcher)

    if x > 0:
        c.move(catcher, -20, 0)


# Move catcher right
def move_right(event):
    (x, y, x1, y1) = c.coords(catcher)

    if x1 < canvas_width:
        c.move(catcher, 20, 0)


# Keyboard controls
c.bind("<Left>", move_left)
c.bind("<Right>", move_right)

c.focus_set()

# Start game
root.after(1000, create_eggs)
root.after(1000, move_eggs)
root.after(1000, catch)

root.mainloop()