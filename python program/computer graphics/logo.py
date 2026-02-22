import turtle

# Set up the turtle window
turtle.setup(width=600, height=400)
turtle.bgcolor("#FFFFFF")
turtle.title("BCA - 4th Semester Logo")

# Create the turtle object
t = turtle.Turtle()

# Draw the B
t.pencolor("#0074C2")
t.fillcolor("#0074C2")
t.begin_fill()
t.left(90)
t.forward(80)
t.right(90)
t.forward(40)
t.right(90)
t.forward(40)
t.left(90)
t.forward(40)
t.right(90)
t.forward(40)
t.end_fill()

# Move the turtle to draw the C
t.penup()
t.goto(80, 0)
t.pendown()

# Draw the C
t.pencolor("#FF69B4")
t.fillcolor("#FF69B4")
t.begin_fill()
t.right(90)
t.forward(80)
t.right(90)
t.forward(40)
t.right(90)
t.forward(80)
t.end_fill()

# Move the turtle to draw the A
t.penup()
t.goto(140, 0)
t.pendown()

# Draw the A
t.pencolor("#FF0000")
t.fillcolor("#FF0000")
t.begin_fill()
t.left(90)
t.forward(80)
t.right(90)
t.forward(40)
t.right(90)
t.forward(40)
t.right(180)
t.forward(40)
t.left(90)
t.forward(40)
t.end_fill()

# Move the turtle to write "4th Semester"
t.penup()
t.goto(220, 0)
t.pendown()

# Write "4th Semester"
t.pencolor("#000000")
t.write("4th Semester", font=("Arial", 18, "bold"))

# Hide the turtle
t.hideturtle()

# Keep the turtle window open until closed manually
turtle.done()
