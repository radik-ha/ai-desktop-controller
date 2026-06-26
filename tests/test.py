from pygame import mixer
import time

mixer.init()

mixer.music.load("audio.mpeg")
mixer.music.play()

print("Playing audio...")

while mixer.music.get_busy():
    time.sleep(1)