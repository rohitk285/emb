from gpiozero import PWMLED, Button
from time import sleep

led = PWMLED(18)     # PWM pin
button = Button(17)

brightness = 0.0
step = 0.1
direction = 1   # 1 = increasing, -1 = decreasing

def change_brightness():
    global brightness, direction
    
    brightness += step * direction
    
    # Clamp and reverse direction at limits
    if brightness >= 1.0:
        brightness = 1.0
        direction = -1
    elif brightness <= 0.0:
        brightness = 0.0
        direction = 1
    
    led.value = brightness
    print(f"Brightness: {brightness:.1f}")

button.when_pressed = change_brightness

# Keep program running
while True:
    sleep(0.1)


"""
Connections
LED (+) → GPIO18 (PWM pin) via 220Ω resistor
LED (-) → GND
Button:
One side → GPIO17
Other side → GND"""