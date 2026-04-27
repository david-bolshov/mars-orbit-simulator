from vpython import *
import numpy as np

# -------------------Set scene----------------------------------
mars_radius = 3.39e6  # in meters
scene = canvas(title='Orbit around Mars', width=800, height=600, background=color.black)
scene.background = color.black
scene.camera.pos = vector(0, 0, 3 * mars_radius)
scene.camera.axis = vector(0, 0, -3 * mars_radius)
scene.range = 1.5 * mars_radius


# -------------------Create Mars--------------------------------
mars = sphere(
    pos=vector(0, 0, 0), 
    radius=mars_radius, 
    emissive=True, 
    texture="mars_texture.jpg",
    mapping="spherical"
    )


# -------------------Create Satellite-----------------------------
satellite_radius = 1e5  # in meters
satellite = sphere(
    pos=vector(mars_radius + satellite_radius + 1e6, 0, 0), 
    radius=satellite_radius, 
    color=color.white, 
    make_trail=True
    )





# -------------------Constants-------------------------------
G = 6.67430e-11  # Gravitational constant in m^3 kg^-1 s^-2
mars_mass = 6.4171e23  # Mass of Mars in kg





sate_velocity = vector(0, np.sqrt(G * mars_mass / (mars_radius + satellite_radius + 1e6)) *1.2  , 0)  # Initial velocity for circular orbit in m/s

dt = 30  # Time step in seconds

while True:
    rate(60)  # Limit the animation to 60 frames per second

    r = satellite.pos - mars.pos
    r_hat = norm(r)

    a_c = -(G * mars_mass / mag(r)**2) * r_hat
    
    sate_velocity = sate_velocity + a_c * dt  # Update satellite velocity 
    satellite.pos = satellite.pos + sate_velocity * dt  # Update satellite position 

   
    
    axis_tilt = vector(0, cos(radians(25.19)), sin(radians(25.19)))
    omega = 2 * np.pi / (24.6 * 3600)  # Mars rotation period in seconds
    mars.rotate(angle=omega *dt, axis=axis_tilt) # Rotate Mars around its axis
    satellite.rotate(angle=omega * dt, axis=axis_tilt) # Rotate satellite around Mars axis