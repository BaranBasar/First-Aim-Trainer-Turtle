import turtle
import tkinter
import random

COMBO_STREAK = 4
FAKE_CHANCE = 0.35
FAKE_LIFETIME = 1000
FAKE_PENALTY = 3

score = 0
high_score = 0
last_score = None
hits = 0
total_clicks = 0
streak = 0
move_token = 0
fake_token = 0
game_over = False

wn = turtle.Screen()
wn.title("My first Turtle")
wn.bgcolor("Black")
wn.setup(width=800, height=600)
wn.tracer(0)

def ask_number(prompt, default, minval, maxval):
    """Pop-up açar. İptal edilirse çökmek yerine varsayılan değeri döndürür."""
    value = wn.numinput("Settings", prompt, default=default, minval=minval, maxval=maxval)
    wn.listen()
    if value is None:
        return default
    return value

game_time = int(ask_number("Game duration (seconds):", 30, 5, 120))
start_time = game_time
speed_seconds = ask_number("Target speed in seconds (e.g. 0.5, 1, 1.5):", 1.0, 0.1, 5.0)
move_speed = int(speed_seconds * 1000)
target_size = ask_number("Target size (1=Small, 2=Medium, 4=Large):", 2, 0.5, 5)
hit_radius = 10 * target_size

button = turtle.Turtle()
button.penup()
button.color("red")
button.shape("circle")
button.shapesize(stretch_wid=target_size, stretch_len=target_size)

fake = turtle.Turtle()
fake.speed(0)
fake.penup()
fake.color("deepskyblue")
fake.shape("circle")
fake.shapesize(stretch_wid=target_size, stretch_len=target_size)
fake.hideturtle()

def make_pen():
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.color("white")
    return t

pen = make_pen()
left_pen = make_pen()
right_pen = make_pen()
msg = make_pen()

def accuracy_text():
    if total_clicks == 0:
        return "-"
    return f"%{round(hits / total_clicks * 100)}"


def update_scoreboard():
    pen.clear()
    pen.goto(0, 260)
    pen.write(f"Score: {score}  |  Time: {game_time}", align="center", font=("Arial", 18, "bold"))

    left_pen.clear()
    left_pen.goto(-380, 260)
    left_pen.write(f"Accuracy: {accuracy_text()}", align="left", font=("Arial", 14, "bold"))
    left_pen.goto(-380, 235)
    left_pen.write(f"Streak: {streak}", align="left", font=("Arial", 14, "normal"))

    right_pen.clear()
    right_pen.goto(380, 260)
    right_pen.write(f"High Score: {high_score}", align="right", font=("Arial", 14, "bold"))
    right_pen.goto(380, 235)
    last_text = "-" if last_score is None else last_score
    right_pen.write(f"Last Score: {last_text}", align="right", font=("Arial", 14, "normal"))


def set_target_color():
    if streak >= COMBO_STREAK:
        button.color("gold")
    else:
        button.color("red")

def place_target():
    global move_token
    move_token += 1
    button.goto(random.randint(-350, 350), random.randint(-250, 220))
    set_target_color()
    wn.ontimer(lambda t=move_token: target_expired(t), move_speed)


def target_expired(token):
    global streak
    if game_over or token != move_token:
        return
    streak = 0
    place_target()
    update_scoreboard()

def spawn_fake():
    global fake_active, fake_token
    while True:
        x = random.randint(-350, 350)
        y = random.randint(-250, 220)
        if button.distance(x, y) > 150:
            break
    fake.goto(x, y)
    fake.showturtle()
    fake_active = True
    fake_token += 1
    wn.ontimer(lambda t=fake_token: fake_expired(t), FAKE_LIFETIME)


def remove_fake():
    global fake_active, fake_token
    fake_token += 1
    fake_active = False
    fake.hideturtle()


def fake_expired(token):
    if token == fake_token:
        remove_fake()

def on_click(x, y):
    global score, hits, total_clicks, streak
    if game_over:
        return

    total_clicks += 1

    if fake_active and fake.distance(x, y) <= hit_radius:
        score -= FAKE_PENALTY
        streak = 0
        remove_fake()
    elif button.distance(x, y) <= hit_radius:
        points = 2 if streak >= COMBO_STREAK else 1
        score += points
        hits += 1
        streak += 1
        place_target()
        if streak >= COMBO_STREAK and not fake_active and random.random() < FAKE_CHANCE:
            spawn_fake()
    else:
        streak = 0

    set_target_color()
    update_scoreboard()

def countdown():
    global game_time
    if game_over:
        return
    game_time -= 1
    update_scoreboard()
    if game_time <= 0:
        end_game()
    else:
        wn.ontimer(countdown, 1000)


def end_game():
    global game_over, high_score, last_score
    game_over = True
    remove_fake()
    button.hideturtle()
    if score > high_score:
        high_score = score
    last_score = score
    update_scoreboard()

    msg.clear()
    msg.goto(0, -20)
    msg.write(f"Game Over!\nScore: {score}\nAccuracy: {accuracy_text()}",
              align="center", font=("Arial", 24, "bold"))
    msg.goto(0, -90)
    msg.write("Press Space to play again", align="center", font=("Arial", 16, "normal"))


def start_game():
    global score, hits, total_clicks, streak, game_over
    score = 0
    hits = 0
    total_clicks = 0
    streak = 0
    game_over = False
    msg.clear()
    remove_fake()
    button.showturtle()
    place_target()
    update_scoreboard()
    wn.ontimer(countdown, 1000)


def restart_game():
    global game_time, start_time
    if not game_over:
        return
    start_time = int(ask_number("Game duration (seconds):", start_time, 5, 120))
    game_time = start_time
    start_game()

def refresh():
    try:
        wn.update()
        wn.ontimer(refresh, 16)
    except (turtle.Terminator, tkinter.TclError):
        pass

wn.onclick(on_click)
wn.onkey(restart_game, "space")
wn.listen()
start_game()
refresh()
turtle.mainloop()
