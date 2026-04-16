from gpiozero import LED, PWMOutputDevice, Button
from time import sleep

# 7-segment pins (a to g)
segments = {
    'a': LED(5),
    'b': LED(6),
    'c': LED(13),
    'd': LED(19),
    'e': LED(26),
    'f': LED(16),
    'g': LED(20)
}

# Digit patterns (common cathode)
digits = {
    0: "abcdef",
    1: "bc",
    2: "abged",
    3: "abgcd",
    4: "fgbc",
    5: "afgcd",
    6: "afgcde",
    7: "abc",
    8: "abcdefg",
    9: "abcfgd"
}

# Buzzer (PWM)
buzzer = PWMOutputDevice(18)

# Button
button = Button(17)

level = 0

def display_digit(num):
    # Turn off all
    for seg in segments.values():
        seg.off()
    
    # Turn on required segments
    for seg in digits[num]:
        segments[seg].on()

def update_system():
    global level
    
    level = (level + 1) % 10
    
    # Update display
    display_digit(level)
    
    # Update buzzer volume (0 to 1)
    buzzer.value = level / 9 if level > 0 else 0
    
    print("Level:", level)

button.when_pressed = update_system

# Initialize
display_digit(level)

while True:
    sleep(0.1)

"""Button
One side → GPIO17
Other → GND
Buzzer (3-pin module)
VCC → 5V
GND → GND
Signal → GPIO18 (PWM pin recommended)"""