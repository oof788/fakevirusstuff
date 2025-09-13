import subprocess
import time

# Kill explorer.exe
subprocess.run("taskkill /f /im explorer.exe", shell=True)
print("Explorer.exe terminated.")

# Wait a few seconds
time.sleep(5)

# Restart explorer.exe
subprocess.run("start explorer.exe", shell=True)
print("Explorer.exe restarted.")
