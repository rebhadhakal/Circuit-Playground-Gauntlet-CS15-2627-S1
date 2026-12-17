"""Task Overview:
Whenever user presses either the A or B buttons:
    - A tune for a nursery rhyme of your choice plays note by note using play_tone()
    - You may look up the notes needed for this to work.
    - Additionally, you may choose to play a different, non-nursery rhyme song. It just so happens that nursery rhymes are typically short and simple.
"""
from adafruit_circuitplayground.express import cpx
import time
# Setup code goes here
# - Import libraries
# - Set NeoPixel brightness
# - Initialize variables
# - Define functions
# - And so on
notes = [
    330, 392, 440, 392,
    330, 294, 262,
    330, 392, 440, 523,
    440, 392, 330
]

while True:
    if cpx.button_a or cpx.button_b:
        for note in notes:
            cpx.play_tone(note, 0.6)
            time.sleep(0.09)
    # Looping code goes here
    # - Checking for inputs
    # - Processing data
    # - Updating outputs
    # - And so on
    pass