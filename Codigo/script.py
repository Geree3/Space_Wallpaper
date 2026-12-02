import os
import sys
import random
import math
from PIL import Image, ImageDraw
from screeninfo import get_monitors
from skyfield import almanac
from skyfield.api import N, S, E, W, load, wgs84

#Variables de almanac
ts = load.timescale()
eph = load('de421.bsp') #de421 es una tabla de ephemeris específica, en este caso de 1900 a 2050
sun = eph['sun']
location = wgs84.latlon(-31.534841344470045 * N, -68.53824209728018 * W) #Localización de la plaza españa
observer = eph['earth'] + location 

screenSize = 0

for m in get_monitors():
    if m.is_primary:
        screenSize = m.width, m.height

print(screenSize)

#Lista de colores dados por la pallete "SLSO8" de la pagina lospec
hex_list = ["0d2b45", "203c56", "544e68", "8d697a", "d08159", "ffaa5e", "ffd4a3", "ffecd6"]

#Convierte hex a rgb jeje
def hextorgb(hex):
    #Le podes ingresar una base a la funcion int(), y devuelve un valor base 10
    r = int(hex[0:2], 16)
    g = int(hex[2:4], 16)
    b = int(hex[4:6], 16)

    return r, g, b

colour_list = [hextorgb(hex) for hex in hex_list]

##sys.argv[0] agarra la primer palabra ingresada cuando se ejecuta el script :O
seed = int(sys.argv[1]) if len(sys.argv) > 1 else random.randrange(1_000_000)

print(seed)
rng = random.Random(seed)

hue = rng.randrange(360)

t0 = load.timescale().now()

apparent = observer.at(t0).observe(eph['saturn barycenter']).apparent()
alt, az, distance = apparent.altaz()

print(f"Altura de Venus: {alt.degrees} grados")
print(f"altitud: {alt.degrees}, azimuth: {az.degrees}, distancia: {distance.km}")

"""
def colour(hue_shift, saturation, brightness):
    return f"hsl({(hue_shift + hue) % 360}, {saturation}%, {brightness}%)"

print(colour(0, 100, 50))

image = Image.new("RGB", (screenSize[0], screenSize[1]))
draw = ImageDraw.Draw(image)

for y in range(screenSize[1]):
    t = y / screenSize[1]
    t *= 0.5
    draw.line([(0, y), (screenSize[0], y)], fill=colour(40 * t, 70, 88 - 30 * t), width=10)

sun_x = rng.randrange(screenSize[0] // 5, screenSize[0] * 4 // 5)
sun_y = rng.randrange(screenSize[1] // 6, screenSize[1] // 2)
r = rng.randrange(80, 200)
draw.ellipse([sun_x - r, sun_y - r, sun_x + r, sun_y + r], fill=colour(20, 90, 94))

path = os.getcwd()
print(path)
image.save(f"wallpaper-{seed}.png")
"""