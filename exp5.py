from gpiozero import DistanceSensor
from time import sleep, time
import sqlite3

# Sensor setup
sensor = DistanceSensor(echo=24, trigger=23)

# Threshold (in meters)
THRESHOLD = 1.0   # Detect person within 1 meter

# Database setup
conn = sqlite3.connect("speed_data.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS sessions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    avg_speed REAL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()

# Variables
prev_distance = None
prev_time = None
speeds = []
in_session = False

while True:
    distance = sensor.distance   # in meters
    current_time = time()

    print(f"Distance: {distance:.2f} m")

    if distance < THRESHOLD:
        # Person detected
        if not in_session:
            print("Session started")
            in_session = True
            speeds = []
            prev_distance = distance
            prev_time = current_time
        
        else:
            # Calculate speed
            delta_d = abs(distance - prev_distance)
            delta_t = current_time - prev_time
            
            if delta_t > 0:
                speed = delta_d / delta_t   # m/s
                speeds.append(speed)
                print(f"Speed: {speed:.2f} m/s")
            
            prev_distance = distance
            prev_time = current_time

    else:
        # Person left
        if in_session:
            print("Session ended")
            in_session = False
            
            if speeds:
                avg_speed = sum(speeds) / len(speeds)
                print(f"Average Speed: {avg_speed:.2f} m/s")
                
                # Store in DB
                cursor.execute("INSERT INTO sessions (avg_speed) VALUES (?)", (avg_speed,))
                conn.commit()
    
    sleep(0.2)


"""Ultrasonic Sensor
VCC → 5V
GND → GND
TRIG → GPIO23
ECHO → GPIO24"""