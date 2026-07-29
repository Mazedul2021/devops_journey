import shutil
from datetime import datetime

total, used, free = shutil.disk_usage("/")

percent_used = (used / total)*100

print (f"Current Disk Usage: {percent_used:.2f}%")

if percent_used > 80:
    message = f"[{datetime.now()}] WARNING: Disk Space is over 80%!\n"
else:
    message = f"[{datetime.now()}] OK: Disk Space is healthy.\n"
with open("server_alert.log", "a") as log_file:
    log_file.write(message)
print("Log written to server_alert.log")
