import psutil
import time
import csv
from datetime import datetime

# Open CSV to store app usage
with open('python_app_usage.csv', mode='a', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Timestamp', 'AppName'])  # Header

    try:
        while True:
            for proc in psutil.process_iter(['name']):
                app_name = proc.info['name']
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                writer.writerow([timestamp, app_name])
            time.sleep(60)  # Track every 60 seconds
    except KeyboardInterrupt:
        print("Tracking stopped")