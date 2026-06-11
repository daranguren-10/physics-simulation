# Physics Simulation

![CI](https://github.com/daranguren-10/physics-simulation/actions/workflows/ci.yml/badge.svg)

Numerical simulations of physical systems in Python, with automated testing via GitHub Actions.

## Simulations

### Simple Pendulum
Euler integration of the equation of motion for a simple pendulum.

- Configurable length, initial angle, and duration
- Generates a motion plot
- Validated against the small-angle analytical period

## Stack
- Python 3.14
- numpy, matplotlib, pytest
- CI/CD: GitHub Actions

## Run locally

```bash
git clone git@github.com:TuUsuario/physics-simulation.git
cd physics-simulation
pip install numpy matplotlib pytest
python src/pendulum.py
python -m pytest tests/ -v
```