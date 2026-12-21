from st7789 import ST7789
from machine import Pin, SPI

# Initialisation SPI et écran 135x240
spi = SPI(baudrate=40000000, miso=Pin(2), mosi=Pin(19, Pin.OUT), sck=Pin(18, Pin.OUT))

from machine import Pin, SPI
import st7789

#spi = SPI(2, baudrate=30000000, sck=Pin(18), mosi=Pin(19), miso=None)
tft = st7789.ST7789(
    spi,
    135,
    240,
    reset=Pin(23, Pin.OUT),
    cs=Pin(5, Pin.OUT),
    dc=Pin(16, Pin.OUT),
    backlight=Pin(4, Pin.OUT),
)
tft.init()   # séquence complète d'init ST7789 (~150 ms)
tft.on()     # allume le rétroéclairage   

# tft = ST7789(spi, 135, 240, cs=Pin(5), dc=Pin(16), rst=None)
Pin(4, Pin.OUT).value(1)  # rétroéclairage


# Dessiner un sapin de Noël (triangles verts + tronc brun)

# Étage haut : sommet (0,-40), base (-30,30) et (30,30)
tft.fill_polygon([(0,-40), (-30,30), (30,30), (0,-40)], 67, 70, 0x07E0)

# Étage bas : plus large
tft.fill_polygon([(0,0), (-40,70), (40,70), (0,0)], 67, 100, 0x06E0)

# Tronc
tft.fill_rect(60, 170, 14, 25, 0x6A12)                      # tronc   