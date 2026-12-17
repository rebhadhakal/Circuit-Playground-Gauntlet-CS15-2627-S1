"""Task Overview:
Whenever the user presses Button A:
    - Increase the count by 1
Whenever the user presses Button B:
    - Decrease the count by 1
While the count is positive, the count should be represented with:
    - A yellow neopixel lit up in the ones place value
    - A red neopixel lit up in the tens place value
    - A blue neopixel lit up in the hundreds place value
    - If there is overlap, the color should appear as expected when those colors are mixed (ie: red and yellow make orange, blue and red make purple, blue and yellow make green, all 3 should make white in this case)
Do not allow the count to be negative
"""

from adafruit_circuitplayground.express import cpx
cpx.pixels.brightness = 0.5
cpx.pixels.fill((0, 0, 0))
import time
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on
cpx.pixels.brightness = 0.5
count = 0
while True:
    if cpx.button_a:
        count += 1
        time.sleep(0.25)
    if cpx.button_b:
        if count > 0:
            count -= 1
        time.sleep(0.25)
    cpx.pixels.fill((0, 0, 0))
    if count >0:
        hundreds =count// 100
        tens = (count -hundreds * 100) //10
        ones = count -hundreds * 100 - tens *10
        cpx.pixels[ones] =(255, 255, 0)
        if count >= 10:
            if tens == ones:
                cpx.pixels[tens] =(255, 128, 0)
            else:
                cpx.pixels[tens] =(255, 0, 0)
        if count >= 100:
            if hundreds == tens and hundreds == ones:
                cpx.pixels[hundreds] = (255, 255, 255)
            elif hundreds == tens:
                cpx.pixels[hundreds] =(180, 0, 255)
            elif hundreds == ones:
                cpx.pixels[hundreds] =(0, 255, 0)
            else:
                cpx.pixels[hundreds] =(0, 0, 255)
    # - Processing data
    # - Updating outputs
    # - And so on
    pass