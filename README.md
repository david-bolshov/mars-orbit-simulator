# Orbit Around Mars

A 3D visualization of four independent satellites orbiting Mars in different planes or starting at different points along their orbits.

## Physical model

Mars is fixed at the origin. Each satellite experiences Newtonian gravity from Mars; the satellites do not exert forces on one another or on Mars. Each starts at an altitude of 1,000 km with a tangential speed of 1.35 times the local circular speed.

The program advances the position and velocity of each satellite using Velocity Verlet integration, with a 30-second time step. First it updates the position using the current acceleration, then calculates the acceleration at the new position and uses the average of both accelerations to update velocity.

## Visualization and limitations

The satellites have colored trails and exaggerated radii for visibility. Stars are decorative. Mars uses a plain color so no external image file is needed. Rotation is visual only and does not affect the gravitational model. Atmospheric drag, propulsion and satellite collisions are not modeled. No quantitative validation study is included.

## Run locally

Open a terminal in this repository with Python installed.

```powershell
python -m pip install -r requirements.txt
python orbit_around_Mars.py
```

VPython opens an interactive visualization in a browser. Stop the program with `Ctrl+C` in the terminal.
