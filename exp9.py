from gpiozero import MotionSensor, LED
from picamera import PiCamera
from time import sleep
from datetime import datetime

# Devices
pir = MotionSensor(17)
led = LED(27)
camera = PiCamera()

# Camera settings (experiment here 👇)
camera.resolution = (1024, 768)
camera.brightness = 60
camera.contrast = 10
camera.image_effect = 'none'   # try: 'negative', 'sketch', 'oilpaint'

def capture_images():
    print("Motion detected!")

    # Blink LED
    for _ in range(5):
        led.on()
        sleep(0.2)
        led.off()
        sleep(0.2)

    # Capture 2 images
    for i in range(2):
        filename = datetime.now().strftime(f"image_%Y%m%d_%H%M%S_{i}.jpg") 
        camera.capture(filename)
        print(f"Captured {filename}")
        sleep(1)

pir.when_motion = capture_images

print("System ready. Waiting for motion...")

while True:
    sleep(1)

"""PIR Motion Sensor
VCC → 5V
GND → GND
OUT → GPIO17

LED
Anode (+) → GPIO27 (via 220Ω resistor)
Cathode (-) → GND

Camera Module
Connect via CSI port on Raspberry Pi
Enable using:
sudo raspi-config
→ Interface Options → Enable Camera"""