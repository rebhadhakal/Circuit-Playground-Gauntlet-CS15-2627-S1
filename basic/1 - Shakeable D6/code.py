"""Task Overview:
Whenever user shakes the Circuit Playground Express:
    - A random integer is chosen between 1-6.
    - The Circuit Playground Express lights up that many NeoPixels in a color of your choice.
"""
from adafruit_circuitplayground.express import cpx
import random
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on
cpx.pixels.brightness = 0.3
cpx.pixels.fill((0, 0, 0))
while True:
    if cpx.shake():
        roll = random.randint(1, 6)
        cpx.pixels.fill((0, 0, 0))
        for pixel in range(roll):
            cpx.pixels[pixel] = (255, 2, 141)
        print(roll)

    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
