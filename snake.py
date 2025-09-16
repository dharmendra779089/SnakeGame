from turtle import Turtle                  # Import the Turtle class (used to create each snake segment).

# Constants controlling starting layout and movement
STARTING_POSITIONS = [(0, 0), (-20, 0), (-40, 0)]  # Three initial coordinates for the snake segments (head at (0,0)).
MOVE_DISTANCE = 25                                 # Number of pixels the head moves each step.
UP = 90                                            # Heading angle for 'up' (degrees).
DOWN = 270                                         # Heading angle for 'down'.
LEFT = 180                                         # Heading angle for 'left'.
RIGHT = 0                                          # Heading angle for 'right'.

class Snake:
    def __init__(self):
        self.segments = []         # List to hold the Turtle objects that make the snake body.
        self.create_snake()        # Build the initial snake segments and place them on screen.
        self.head = self.segments[0]  # The first segment in the list is treated as the snake's head.

    def create_snake(self):
        for position in (STARTING_POSITIONS):  # Loop over the three starting positions.
            self.add_segment(position) # Add the segment to the snake's segment list.

    def add_segment(self, position):
        new_segment = Turtle()             # Create a new Turtle for the new segment.
        new_segment.color("white")         # Make it white.
        new_segment.shape("square")        # Square shape.
        new_segment.penup()                # Pen up to avoid drawing.
        new_segment.goto(position)         # Position it at the given coordinates.
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())  # Add a new segment at the position of the last segment.


    def move(self):
        # Move each segment to the position of the segment in front of it.
        # Loop backwards from the last segment index to 1 (so the head (index 0) is not moved this way).
        for segment_num in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[segment_num - 1].xcor()  # Get the x of the segment ahead of current one.
            new_y = self.segments[segment_num - 1].ycor()  # Get the y of that segment.
            self.segments[segment_num].goto(new_x, new_y) # Move current segment to that position.
        self.head.forward(MOVE_DISTANCE)  # Finally move the head forward by MOVE_DISTANCE pixels.

    def up(self):
        #if self.head.heading() != DOWN:    # Prevent reversing: only change to up if currently not moving down.
        self.head.setheading(UP)       # Set the head's direction to up (90 degrees).

    def down(self):
        #if self.head.heading() != UP:      # Prevent reversing: only change to down if currently not moving up.
        self.head.setheading(DOWN)     # Set the head's direction to down (270 degrees).

    def left(self):
        #if self.head.heading() != RIGHT:   # Prevent reversing: only change to left if currently not moving right.
        self.head.setheading(LEFT)     # Set the head's direction to left (180 degrees).

    def right(self):
        #if self.head.heading() != LEFT:    # Prevent reversing: only change to right if currently not moving left.
        self.head.setheading(RIGHT)    # Set the head's direction to right (0 degrees).
