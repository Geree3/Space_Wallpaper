from PIL import Image, ImageDraw
from screeninfo import get_monitors

screenSize = 0

for m in get_monitors():
    if m.is_primary:
        screenSize = m.width, m.height

print(screenSize)