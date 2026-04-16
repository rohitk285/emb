from gpiozero import LED
from time import sleep

# Define LEDs
leds = [LED(17), LED(18), LED(27), LED(22)]

while True:
    # Forward pattern
    for led in leds:
        led.on()
        sleep(0.3)
        led.off()
    
    # Reverse pattern
    for led in reversed(leds):
        led.on()
        sleep(0.3)
        led.off()


"""Connect 4 LEDs to GPIO pins:
LED1 → GPIO17
LED2 → GPIO18
LED3 → GPIO27
LED4 → GPIO22
Each LED → series resistor (220Ω) → GND"""