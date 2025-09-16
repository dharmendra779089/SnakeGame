from turtle import Turtle        # Import the Turtle class (used to draw shapes).
import random                    # Import random (to generate random x, y positions for food).

# Define the Food class that will be used in the Snake game
class Food(Turtle):
    def __init__(self):
        super().__init__()       # Call the parent (Turtle) constructor so Food acts like a Turtle.
        self.shape("circle")     # Set food shape to a circle.
        self.penup()             # Lift the pen so it doesn’t draw lines when moving.
        self.color("blue")       # Make the food blue in color.
        self.shapesize(stretch_len=1, stretch_wid=1)  # Set the food’s size (1x1 makes it a small circle).
        self.speed("fastest")    # Make the food move instantly (no slow animation).
        self.refresh()           # Call refresh() once to place food at a random location when game starts.

    # Function to move the food to a new random position
    def refresh(self):
        random_x = random.randint(-660, 660)   # Pick a random x position inside game boundaries.
        random_y = random.randint(-260, 260)   # Pick a random y position inside game boundaries.
        self.goto(random_x, random_y)          # Move the food to the new random position.
