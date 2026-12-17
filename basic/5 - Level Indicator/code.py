"""Task Overview:
The Circuit Playground Express in continuously checking its accelerometer values. There should be a deadzone for both x and y that ranges between -1 and 1 to indicate being level on that axis.
    - If x > 1 then pixels 5-9 should light up red
    - If x < 1 then pixels 0-4 should light up red
    - If y > 1 then pixels 0-2 and 7-9 should light up red
    - If y < 1 then pixels 2-7 should light up red
    - If the Circuit Playground is in the deadzone for both x and y, all 10 pixels should light up green
    - If the Circuit Playground is not in the deadzone, then it should also start a tone to indicate that it is not level
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.5
while True:
    x = cpx.acceleration
    y=cpx.acceleration
    z=cpx.acceleration
    if x >= -1 and x <= 1 and y >= -1 and y <= 1:
        cpx.stop_tone()
        cpx.pixels.fill((0, 255, 0))
    else:
        cpx.start_tone(500)
        cpx.pixels.fill((0, 0, 0))
        if x > 1:
            for i in range(5, 10):
                cpx.pixels[i] = (255,89,89)
        if x < -1:
            for i in range(5):
                cpx.pixels[i] = (255,89,89)
        if y > 1:
            for i in [0, 1, 2, 7, 8, 9]:
                cpx.pixels[i] = (255,89,89)
        if y < -1:
            for i in range(2, 8):
                cpx.pixels[i] = (255,89,89)
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on

while True:
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    pass