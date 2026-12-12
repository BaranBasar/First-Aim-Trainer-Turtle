# 🎯 Aim Trainer (Python Turtle)

A customizable FPS-style Aim Trainer game built with Python's built-in `turtle` and `random` modules. Inspired by classic aim-training drills
(such as CS2 / Aim Lab) and developed as a hands-on project during the **100 Days of Python** bootcamp.

## ✨ Features
* **Customizable Duration:** Set your own training session length (5s – 120s).
* **Adjustable Target Speed:** Control how fast the target teleports to a new location (from `0.1s` reflex mode up to `5.0s`).
* **Dynamic Target Size:** Adjust target scale (`0.5` to `5.0`) to practice both precision flicks and wide tracking.
* **Instant Teleport Mechanics:** Uses zero-delay movement and timer token management so targets snap instantly and stay put for the full interval after each hit.
* **Live Scoreboard & Countdown:** Real-time score and remaining time display.

## 🛠️ Built With
* **Python 3**
* `turtle` (Graphics, event handling, and `ontimer` loops)
* `random` (Coordinate generation)

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone (https://github.com/BaranBasar/First-Aim-Trainer-Turtle)
   ```
2. Navigate to the project folder and run `main.py`:
   ```bash
   python main.py
   ```
3. Enter your preferred duration, speed, and target size in the pop-up dialogs to start playing.

## 📝 Acknowledgments & Development Notes
* Inspired by the *"Catch The Turtle"* challenge in Atıl Samancıoğlu's Python Bootcamp.
* Basic click-counter and screen setup concepts were researched via Python documentation and community Q&A resources (StackOverflow),
* then expanded with custom teleportation mechanics, dynamic user inputs, and a countdown system.
