import matplotlib.pyplot as plt
import numpy as np

def plot_cubic_curve():
    t = np.linspace(0, 1, 100)  # Parameter range for the curve
    x = (1 - t) ** 3 + 3 * t * (1 - t) ** 2 + 3 * t ** 2 * (1 - t) + t ** 3  # X-coordinate of the curve
    y = (1 - t) ** 3 + 3 * t * (1 - t) ** 2 - 3 * t ** 2 * (1 - t) - t ** 3  # Y-coordinate of the curve

    plt.plot(x, y, color='blue')  # Plotting the curve
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Cubic Curve Representation')
    plt.grid(True)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

# Calling the function to plot the cubic curve
plot_cubic_curve()
