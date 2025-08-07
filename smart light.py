@@ -0,0 +1,52 @@
# ------------------- smart_street_light_logger.py -------------------
# Python script to read data from Arduino and log it into CSV

import serial
import time
import csv
from datetime import datetime

# ---- Configuration ----
SERIAL_PORT = 'COM3'  # Change this to match your Arduino port
BAUD_RATE = 9600
LOG_FILE = 'light_log.csv'
THRESHOLD = 400  # LDR threshold for darkness

# ---- Setup Serial ----
try:
    arduino = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Wait for Arduino to initialize
    print("Connected to Arduino on", SERIAL_PORT)
except Exception as e:
    print("Error connecting to Arduino:", e)
    exit()

# ---- Initialize Log File with Headers (if not present) ----
with open(LOG_FILE, mode='a', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["Timestamp", "LDR Value", "Street Light Status"])

# ---- Continuous Data Reading and Logging ----
try:
    while True:
        raw_data = arduino.readline().decode('utf-8').strip()
        if raw_data:
            try:
                ldr_value = int(raw_data)
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                status = "ON" if ldr_value < THRESHOLD else "OFF"

                print(f"[{timestamp}] LDR: {ldr_value} → Light: {status}")

                with open(LOG_FILE, mode='a', newline='') as file:
                    writer = csv.writer(file)
                    writer.writerow([timestamp, ldr_value, status])

            except ValueError:
                print("Invalid data from Arduino:", raw_data)

except KeyboardInterrupt:
    print("\nLogging stopped by user.")

finally:
    arduino.close()