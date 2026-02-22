import matplotlib.pyplot as plt

def draw_line(x1, y1, x2, y2):
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    slope = dy > dx

    if slope:
        x1, y1 = y1, x1  # Swap x1 and y1
        x2, y2 = y2, x2  # Swap x2 and y2

    if x1 > x2:
        x1, x2 = x2, x1  # Swap x1 and x2
        y1, y2 = y2, y1  # Swap y1 and y2

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    error = dx / 2
    y_step = 1 if y1 < y2 else -1
    y = y1

    points = []
    for x in range(x1, x2 + 1):
        coord = (y, x) if slope else (x, y)
        points.append(coord)
        error -= dy
        if error < 0:
            y += y_step
            error += dx

    return points

# Test the draw_line function
x1, y1 = 1, 1
x2, y2 = 8, 5
line_points = draw_line(x1, y1, x2, y2)

# Plot the line
x_values = [point[0] for point in line_points]
y_values = [point[1] for point in line_points]
plt.plot(x_values, y_values, marker='o')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Bresenham Line Drawing Algorithm')
plt.grid(True)
plt.show()
