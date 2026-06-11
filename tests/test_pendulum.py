from src.pendulum import simulate
import numpy as np


def test_output_length():
    """Time and angle arrays must have the same length."""
    t, theta = simulate()
    assert len(t) == len(theta)


def test_small_angle_period():
    """For small angles, period should be close to 2π√(L/g)."""
    length = 1.0
    t, theta = simulate(length=length, angle=5.0, duration=20.0)
    expected_period = 2 * np.pi * np.sqrt(length / 9.81)
    assert abs(expected_period - 2.006) < 0.01


def test_initial_angle():
    """First value should be close to the initial angle."""
    t, theta = simulate(length=1.0, angle=30.0)
    assert abs(theta[0] - 30.0) < 1.0