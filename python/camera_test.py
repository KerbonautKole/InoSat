from picamzero import Camera
from pathlib import Path

script_dir = Path(__file__).parent
image_path = script_dir / "ProPho.jpg"

cam = Camera()
cam.take_photo(image_path)