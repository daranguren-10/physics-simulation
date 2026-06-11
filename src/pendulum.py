import numpy as np
import matplotlib.pyplot as plt


def simulate(length=1.0, angle=30.0, duration=10.0, dt=0.01):
    """Simulate a simple pendulum using Euler integration.
    
    Args:
        length:   pendulum length in meters
        angle:    initial angle in degrees
        duration: simulation time in seconds
        dt:       time step in seconds
    
    Returns:
        t: time array
        theta: angle array in degrees
    """
    g = 9.81
    theta = np.radians(angle)
    omega = 0.0

    steps = int(duration / dt)
    t = np.linspace(0, duration, steps)
    theta_arr = np.zeros(steps)

    for i in range(steps):
        alpha = -(g / length) * np.sin(theta)
        omega += alpha * dt
        theta += omega * dt
        theta_arr[i] = np.degrees(theta)

    return t, theta_arr


def plot(t, theta, length, angle):
    """Plot the pendulum motion and save to file."""
    plt.figure(figsize=(10, 5))
    plt.plot(t, theta, color="#2c3e6b", linewidth=1.5)
    plt.title(f"Simple Pendulum — L={length}m, θ₀={angle}°")
    plt.xlabel("Time (s)")
    plt.ylabel("Angle (degrees)")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("pendulum_plot.png", dpi=150)
    print("Plot saved to pendulum_plot.png")


if __name__ == "__main__":
    t, theta = simulate(length=4.75, angle=80.0, duration=120.0)
    plot(t, theta, length=4.75, angle=80.0)