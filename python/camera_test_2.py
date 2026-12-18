import time
from libcamera import controls
from libcamera import Transform
from picamera2 import Picamera2 as picam


picam2 = picam()
config = picam2.create_still_configuration(
	main={"size": (4608, 2592)},
	transform=Transform(hflip=1, vflip=1),
	buffer_count=3,
)
picam2.configure(config)
picam2.start()
time.sleep(10)
focused = picam2.autofocus_cycle()
if focused:
	print("focused")
else:
	print("not focused")

picam2.capture_file("ProPho2.jpg")
picam2.stop()
