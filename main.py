import turtle
import random

score = 0
move_token = 0

wn = turtle.Screen()
wn.title("My first Turtle")
wn.bgcolor("Black")
wn.setup(width=800, height=600)
game_time = int(wn.numinput("Settings", "Game duration (seconds):", default=30, minval=5, maxval=120))
speed_seconds = wn.numinput("Settings", "Target speed in seconds (e.g. 0.5, 1, 1.5):", default=1.0, minval=0.1, maxval=5.0)
move_speed = int(speed_seconds * 1000)
target_size = wn.numinput("Settings", "Target size (1=Small, 2=Medium, 4=Large):", default=2, minval=0.5, maxval=5)

button=turtle.Turtle()
button.speed(0)
button.penup()
button.color("red")
button.shape("circle")
button.shapesize(stretch_wid=target_size, stretch_len=target_size)


pen=turtle.Turtle()
pen.write(f"Score: {score}  |  Time: {game_time}", align="center", font=("Arial", 18, "bold"))
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0,260)
pen.write(f"Score: {score}  |  Time: {game_time}", align="center", font=("Arial", 18, "bold"))
def update_scoreboard():
    pen.clear()
    pen.write(f"Score: {score}  |  Time: {game_time}", align="center", font=("Arial", 18, "bold"))

def click(x, y):
    global score, move_token
    if game_time > 0:
        score += 1
        update_scoreboard()
        move_token += 1
        button.goto(random.randint(-350, 350), random.randint(-250, 220))
        wn.ontimer(lambda t=move_token: move_target(t), move_speed)

def move_target(token=0):
    if game_time > 0 and token == move_token:
        button.goto(random.randint(-350, 350), random.randint(-250, 220))
        wn.ontimer(lambda t=token: move_target(t), move_speed)


def countdown():
    global game_time
    if game_time > 0:
        game_time -= 1
        update_scoreboard()
        wn.ontimer(countdown, 1000)
    else:
        button.hideturtle()
        pen.goto(0, 0)
        pen.write(f"Game Over! Final Score: {score}", align="center", font=("Arial", 24, "bold"))

move_target()
countdown()

turtle.listen()
button.onclick(click)
turtle.mainloop()