from turtle import Turtle                 # Import Turtle class for drawing text on screen.

# Constants for font style and alignment
FONT = ("Courier", 24, "normal")          # Font used to display score.
ALLIGNMENT = "center"                     # Align text to center.

class Scoreboard(Turtle):                 # Scoreboard is a Turtle (inherits Turtle’s features).
    def __init__(self):                   # Constructor: runs when a new Scoreboard is created.
        super().__init__()                # Initialize the parent Turtle class.
        self.score = 0                    # Start score at 0.
        self.color("white")               # Score text will be white.
        self.penup()                      # Don’t draw lines while moving the Turtle.
        self.hideturtle()                 # Hide the Turtle icon (only show text).
        self.goto(0, 260)                 # Move Turtle near the top of the screen (y=260).
        self.update_scoreboard()          # Display the initial score on screen.

    def update_scoreboard(self):          # Function to update score display.
        self.clear()                      # Clear old score from screen.
        self.write(f"Score: {self.score}",# Write new score text.
                   align=ALLIGNMENT,      # Center alignment (defined earlier).
                   font=FONT)             # Use Courier font size 24.

    def increase_score(self):             # Function to increase score.
        self.score += 1                   # Add 1 to the score.
        self.update_scoreboard()          # Refresh display with new score.

    def game_over(self):                  # Function to show "Game Over".
        self.goto(0, 0)                   # Move Turtle to center of the screen.
        self.write("GAME OVER",           # Write "GAME OVER" text.
                   align="center",        # Align center.
                   font=("Courier", 36, "normal"))  # Bigger font size for emphasis.
