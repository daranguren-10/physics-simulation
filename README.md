# Physics Simulation

![CI](https://github.com/daranguren-10/physics-simulation/actions/workflows/ci.yml/badge.svg)

Numerical simulations of physical systems in Python, with automated testing via GitHub Actions.

---

## Simple Pendulum

The pendulum came up in one of my first physics lectures. What caught my attention was how something that simple turns out to be a model for a surprising range of phenomena: circular motion, waves, oscillators. So I wanted to actually build it and see how it behaves when you change the parameters.

The simulation uses Euler integration to solve the equation of motion step by step. I also applied the small-angle approximation to simplify the problem - and it held up better than I expected when I ran the tests against the analytical period.

This is my first project working with Git and CI/CD. Getting the pieces to fit together, the simulation, the tests, the automated pipeline, was genuinely satisfying. It also helped me to realize the importance of commiting and altering the project. 

## Run it

```bash
git clone git@github.com:TuUsuario/physics-simulation.git
cd physics-simulation
pip install numpy matplotlib pytest
python src/pendulum.py       # generates pendulum_plot.png
python -m pytest tests/ -v   # runs 3 tests
```

## Stack

- Python 3.14 — numpy, matplotlib, pytest
- CI/CD: GitHub Actions

## What's next

- Damped pendulum (with friction)
- Driven pendulum (external force)
- Double pendulum
- Runge-Kutta integrator to improve accuracy over Euler