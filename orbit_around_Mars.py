from vpython import canvas, color, local_light, mag, norm, rate, sphere, vector
from math import cos, radians, sin
import numpy as np

# -------------------Set scene----------------------------------
mars_radius = 3.39e6  # in meters
scene = canvas(title='Orbit around Mars', width=800, height=600, background=color.black)
scene.camera.pos = vector(0, 0, 3 * mars_radius)
scene.camera.axis = vector(0, 0, -3 * mars_radius)
scene.range = 4 * mars_radius


# -------------------Create Mars--------------------------------
mars = sphere(
    pos=vector(0, 0, 0),
    radius=mars_radius,
    emissive=True,
    color=vector(0.8, 0.32, 0.15)
    )


# -------------------Create Satellite-----------------------------
satellite_radius = 3e5  # in meters
satellite = sphere(
    pos=vector(mars_radius + 1e6, 0, 0),
    radius=satellite_radius,
    color=color.white,
    make_trail=True
    )


# -------------------Create Second Satellite-----------------------------
satellite2 = sphere(
    pos=vector(mars_radius + 1e6, 0, 0),
    radius=satellite_radius,
    color=color.red,
    make_trail=True
    )

# -------------------Create Third Satellite-----------------------------
satellite3 = sphere(
    pos=vector(-(mars_radius + 1e6), 0, 0),
    radius=satellite_radius,
    color=color.blue,
    make_trail=True
    )

# -------------------Create Fourth Satellite-----------------------------
satellite4 = sphere(
    pos=vector(-(mars_radius + 1e6), 0, 0),
    radius=satellite_radius,
    color=color.green,
    make_trail=True
    )

# -------------------Create Decorative Stars-----------------------------
num_stars = 100
for _ in range(num_stars):
    star_pos = vector(np.random.uniform(-5 * mars_radius, 5 * mars_radius),
                      np.random.uniform(-5 * mars_radius, 5 * mars_radius),
                      np.random.uniform(-5 * mars_radius, 5 * mars_radius))
    sphere(pos=star_pos, radius=1e4, color=color.white)



# -------------------Lighting-------------------------------
light = local_light(pos=vector(0, 0, 0), color=color.white)


# -------------------Constants-------------------------------
G = 6.67430e-11  # Gravitational constant in m^3 kg^-1 s^-2
mars_mass = 6.4171e23  # Mass of Mars in kg

satellite_velocity = vector(0, np.sqrt(G * mars_mass / (mars_radius + 1e6)) *1.35  , 0)
satellite2_velocity = vector(0, 0, np.sqrt(G * mars_mass / (mars_radius + 1e6)) *1.35 )
satellite3_velocity = vector(0, 0, np.sqrt(G * mars_mass / (mars_radius + 1e6)) *1.35 )
satellite4_velocity = vector(0, np.sqrt(G * mars_mass / (mars_radius + 1e6)) *1.35  , 0)

dt = 30  # Time step in seconds
axis_tilt = vector(0, cos(radians(25.19)), sin(radians(25.19)))
omega = 2 * np.pi / (24.6 * 3600)  # Mars rotation period in seconds


def gravitational_acceleration(position):
    """Return the acceleration due to Mars at the given position."""
    r = position - mars.pos
    r_hat = norm(r)
    return -(G * mars_mass / mag(r)**2) * r_hat

while True:
    rate(60)  # Limit the animation to 60 frames per second

    # First satellite motion
    a_c = gravitational_acceleration(satellite.pos)
    new_position = satellite.pos + satellite_velocity * dt + 0.5 * a_c * dt**2
    new_a_c = gravitational_acceleration(new_position)

    satellite_velocity = satellite_velocity + 0.5 * (a_c + new_a_c) * dt
    satellite.pos = new_position

    # Second satellite motion
    a_c2 = gravitational_acceleration(satellite2.pos)
    new_position2 = satellite2.pos + satellite2_velocity * dt + 0.5 * a_c2 * dt**2
    new_a_c2 = gravitational_acceleration(new_position2)

    satellite2_velocity = satellite2_velocity + 0.5 * (a_c2 + new_a_c2) * dt
    satellite2.pos = new_position2

    #Third satellite motion
    a_c3 = gravitational_acceleration(satellite3.pos)
    new_position3 = satellite3.pos + satellite3_velocity * dt + 0.5 * a_c3 * dt**2
    new_a_c3 = gravitational_acceleration(new_position3)

    satellite3_velocity = satellite3_velocity + 0.5 * (a_c3 + new_a_c3) * dt
    satellite3.pos = new_position3

    #Fourth satellite motion
    a_c4 = gravitational_acceleration(satellite4.pos)
    new_position4 = satellite4.pos + satellite4_velocity * dt + 0.5 * a_c4 * dt**2
    new_a_c4 = gravitational_acceleration(new_position4)

    satellite4_velocity = satellite4_velocity + 0.5 * (a_c4 + new_a_c4) * dt
    satellite4.pos = new_position4


    mars.rotate(angle=omega *dt, axis=axis_tilt) # Rotate Mars around its axis (visual only)
