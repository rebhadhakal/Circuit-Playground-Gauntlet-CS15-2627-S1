"""Task Overview:
Whenever the light detected by the Circuit Playground Express drops below a certain threshold:
    - The NeoPixels light up.

Whenever the light detected rises above a certain threshold:
    - The NeoPixels turn off.
You may choose the threshold value so that the program works in an expected way.
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.5
cpx.pixels.fill((0, 0, 0))
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    light = cpx.light
    if light <50:
        cpx.pixels.fill((255, 2, 141))
    else:
        cpx.pixels.fill((0, 0, 0))
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    pass