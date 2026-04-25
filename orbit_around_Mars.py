from vpython import *
import numpy as np

# -------------------Set scene----------------------------------
scene = canvas(title='Orbit around Mars', width=800, height=600, background=color.black)
scene.backgorund = color.black
scene.camera.pos = vector(0, 0, 10)
scene.camera.axis = vector(0, 0, -10)

# -------------------Create Mars--------------------------------
mars_radius = 3.39e6  # in meters
mars = sphere(
    pos=vector(0, 0, 0), 
    radius=mars_radius, 
    emissive=True, 
    texture="mars_texture.jpg",
    mapping="spherical"
    )


while True:
    rate(60)  # Limit the animation to 60 frames per second
    mars.rotate(angle=0.01, axis=vector(0, 1, 0))  # Rotate Mars around its axis