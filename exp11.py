from gpiozero import LED, DigitalInputDevice
from time import sleep

sensor = DigitalInputDevice(17)
led = LED(27)

while True:
    if sensor.value == 0:   # alcohol detected (usually LOW)
        print("⚠️ Alcohol Detected!")
        led.on()
    else:
        print("No Alcohol")
        led.off()
    
    sleep(0.5)


"""
MQ3 Module Pins
VCC → 5V
GND → GND
DO (Digital Out) → GPIO17
"""