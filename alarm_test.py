import winsound
import time

print("Alarm starting...")

for i in range(5):

    winsound.Beep(2500,500)
    winsound.Beep(1200,500)

print("Done")