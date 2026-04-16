from gpiozero import DistanceSensor, LED
from time import sleep

# Ultrasonic sensor
sensor = DistanceSensor(echo=24, trigger=23)

# LED indicator
led = LED(17)

THRESHOLD = 0.1   # in meters (0.1 m = 10 cm)

while True:
    distance = sensor.distance   # value between 0 and 1 (meters)
    
    print(f"Distance: {distance*100:.1f} cm")
    
    if distance < THRESHOLD:
        led.on()
        print("Object detected nearby!")
    else:
        led.off()
    
    sleep(0.5)