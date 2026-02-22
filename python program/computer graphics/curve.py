import matplotlib.pyplot as plt
import numpy as np

def plot_curve():
    t = np.arange(0, 2*np.pi, 0.01)  # Parameter range for the curve
    x = 10 * np.cos(t)              # X-coordinate of the curve
    y = 10 * np.sin(t)              # Y-coordinate of the curve

    plt.plot(x, y, color='blue')    # Plotting the curve
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('Curve Representation')
    plt.grid(True)
    plt.gca().set_aspect('equal', adjustable='box')
    plt.show()

# Calling the function to plot the curve
plot_curve()
