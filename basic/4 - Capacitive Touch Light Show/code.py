"""Task Overview:
Whenever user touches a capacitive touch pad:
    - The associated NeoPixel turns on or off, switching between its current state.
    - The associated NeoPixels are as follows:
        - A1 - 5, 6
        - A2 - 7, 8
        - A3 - 9
        - A4 - 0
        - A5 - 1, 2
        - A6 - 3
        - A7 - 4
"""
from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.5
cpx.pixels.fill((0, 0, 0))
lights = [False, False, False, False, False, False, False, False, False, False]
previous_touch = [False, False, False, False, False, False, False]
groups = [
    [5, 6],
    [7, 8],
    [9],
    [0],
    [1, 2],
    [3],
    [4]
]
while True:
    touch = [
        cpx.touch_A1,
        cpx.touch_A2,
        cpx.touch_A3,
        cpx.touch_A4,
        cpx.touch_A5,
        cpx.touch_A6,
        cpx.touch_A7
    ]
    for i in range(7):
        if touch[i] and not previous_touch[i]:
            for pixel in groups[i]:
                lights[pixel] = not lights[pixel]
                if lights[pixel]:
                    cpx.pixels[pixel] = (255, 2, 141)
                else:
                    cpx.pixels[pixel] = (0, 0, 0)
        previous_touch[i] = touch[i]
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    pass