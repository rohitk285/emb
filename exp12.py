import board
import busio
import adafruit_bmp280
import time

i2c = busio.I2C(board.SCL, board.SDA)
bmp280 = adafruit_bmp280.Adafruit_BMP280_I2C(i2c)

while True:
    print(f"Temp: {bmp280.temperature:.2f} °C")
    print(f"Pressure: {bmp280.pressure:.2f} hPa")
    print("------")
    time.sleep(2)


"""
| BMP280 | Raspberry Pi        |
| ------ | ------------------- |
| VCC    | 3.3V                |
| GND    | GND                 |
| SCL    | GPIO3 (SCL)         |
| SDA    | GPIO2 (SDA)         |
| CSB    | **Connect to 3.3V** |
| SDO    | GND                 |


i2cdetect -y 1
If 0x76 → SDO = GND
If 0x77 → SDO = 3.3V
"""