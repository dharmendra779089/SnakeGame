import time                              # Import time module to pause between each game loop (controls speed).
from turtle import Turtle, Screen        # Import Turtle graphics classes: Turtle (for drawing objects), Screen (for game window).

from scoreboard import Scoreboard        # Import custom Scoreboard class to display score and game over message.
from snake import Snake                  # Import custom Snake class (handles snake creation and movement).
from food import Food                    # Import custom Food class (handles the random food placement).

# ------------------ SETUP -------------------
screen = Screen()                         # Create the game window.
screen.setup(width=1400, height=600)      # Set the window size to 1400x600 pixels.
screen.bgcolor("black")                   # Set background color to black.
screen.title("Snake Game")                # Title of the window.
screen.tracer(0)                          # Turn off auto-refresh; we'll update manually for smoother animation.

snake = Snake()                           # Create a snake object (this initializes its body segments).
food = Food()                             # Create a food object (this spawns food at a random position).
scoreboard = Scoreboard()                 # Create a scoreboard object (starts score at 0).

# ------------------ CONTROLS -------------------
screen.listen()                           # Make the screen listen for keyboard input.
screen.onkey(snake.left, "Left")          # Left arrow key → call snake.left() to turn snake left.
screen.onkey(snake.right, "Right")        # Right arrow key → call snake.right() to turn snake right.
screen.onkey(snake.up, "Up")              # Up arrow key → call snake.up() to turn snake upward.
screen.onkey(snake.down, "Down")          # Down arrow key → call snake.down() to turn snake downward.

# ------------------ GAME LOOP -------------------
game_on = True                            # Variable to control the loop (game keeps running while True).
while game_on:                            # Start the main game loop.
    screen.update()                       # Update the screen with all object movements.
    time.sleep(0.1)                       # Pause for 0.1 seconds (makes snake speed slower).
    snake.move()                          # Move the snake forward (snake class decides how).

    # --- Detect collision with food ---
    if snake.head.distance(food) < 20:    # If the snake's head is close enough to the food:
        food.refresh()                    # Move the food to a new random location.
        scoreboard.increase_score()       # Increase the score by 1 and update display.
        snake.extend()                    # Add a new segment to the snake body (make it longer).

    # --- Detect collision with walls ---
    if (snake.head.xcor() > 695 or        # If head crosses right wall boundary...
        snake.head.xcor() < -695 or       # OR crosses left wall boundary...
        snake.head.ycor() > 295 or        # OR crosses top wall boundary...
        snake.head.ycor() < -295):        # OR crosses bottom wall boundary...
        game_on = False                   # Stop the game loop.
        scoreboard.game_over()            # Display "Game Over" on the screen.

    # --- Detect collision with tail ---
    #for segment in snake.segments[1:]:    # Loop through all snake segments except the head.
        #if snake.head.distance(segment) < 10:  # If head is too close to any segment:
            #game_on = False               # Stop the game loop.
            #scoreboard.game_over()        # Display "Game Over" on the screen.

# ------------------ EXIT -------------------
screen.exitonclick()                      # Close the game when the user clicks on the screen.
