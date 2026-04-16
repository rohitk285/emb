from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

try:
    print("Place your RFID tag near the reader...")
    
    while True:
        id, text = reader.read()
        
        print(f"Tag ID: {id}")
        print(f"Text: {text}")
        print("----------------------")

except KeyboardInterrupt:
    print("Program stopped")


# Write code:
from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

try:
    text = input("Enter data to write: ")
    print("Place tag to write...")
    
    reader.write(text)
    print("Written successfully!")

finally:
    print("Done")

"""
sudo raspi-config

→ Interface Options → Enable SPI

| RC522 Pin | Raspberry Pi Pin (BCM) |
| --------- | ---------------------- |
| VCC       | 3.3V                   |
| GND       | GND                    |
| SDA (SS)  | GPIO8 (CE0)            |
| SCK       | GPIO11                 |
| MOSI      | GPIO10                 |
| MISO      | GPIO9                  |
| RST       | GPIO25                 |

"""