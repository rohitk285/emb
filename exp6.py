from gpiozero import LED, DigitalInputDevice
from time import sleep

# LED
led = LED(27)

# MQ2 digital output
sensor = DigitalInputDevice(17)

while True:
    if sensor.value == 0:   # Gas detected (adjust if needed)
        led.on()
        print("⚠️ Gas Detected!")
    else:
        led.off()
        print("No Gas")
    
    sleep(0.5)