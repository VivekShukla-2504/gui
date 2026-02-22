import matplotlib.pyplot as plt

def draw_circle(center_x, center_y, radius):
    x = 0
    y = radius
    d = 3 - 2 * radius

    points = []

    while x <= y:
        # Octant 1
        points.append((center_x + x, center_y + y))
        # Octant 2
        points.append((center_x + y, center_y + x))
        # Octant 3
        points.append((center_x - y, center_y + x))
        # Octant 4
        points.append((center_x - x, center_y + y))
        # Octant 5
        points.append((center_x - x, center_y - y))
        # Octant 6
        points.append((center_x - y, center_y - x))
        # Octant 7
        points.append((center_x + y, center_y - x))
        # Octant 8
        points.append((center_x + x, center_y - y))

        if d < 0:
            d += 4 * x + 6
        else:
            d += 4 * (x - y) + 10
            y -= 1
        x += 1

    return points

# Test the draw_circle function
center_x, center_y = 5, 5
radius = 4
circle_points = draw_circle(center_x, center_y, radius)

# Plot the circle
x_values = [point[0] for point in circle_points]
y_values = [point[1] for point in circle_points]
plt.scatter(x_values, y_values, color='black')
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Bresenham Circle Drawing Algorithm')
plt.grid(True)
plt.gca().set_aspect('equal', adjustable='box')
plt.show()
