# lib micropySX126X télécharger les 3 fichers sx1262 sx126x _sx126x
# changer la ligne sx = SX1262(spi_bus=1, clk=7, mosi=9, miso=8, cs=5, irq=2, rst=3, gpio=4) pour esp32S3
# currentLimit=140.0 pour XIAO


from sx1262 import SX1262
import time
from machine import Pin, SoftI2C
import ssd1306

i = 0
i2c = SoftI2C(scl=Pin(6), sda=Pin(7), freq=400000)
print("Adresses I2C :", [hex(a) for a in i2c.scan()])   # doit afficher 0x3c
oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=0x3C)

oled.fill(0)                      # efface l'écran
oled.text("TCXO", 10, 0)
oled.text("ESP32C3", 10, 30)
oled.show()                       # envoie le contenu à l'écran
time.sleep(2)

def cb(events):
    if events & SX1262.RX_DONE:
        msg, err = sx.recv()
        error = SX1262.STATUS[err]
        print('Receive: {}, {}'.format(msg, error))
        oled.fill(0)
        oled.text("RSSI:", 0, 0)
        oled.text(str(sx.getRSSI()), 40, 0)
        oled.text("SNR:", 0, 20)
        oled.text(str(sx.getSNR()), 40, 20)
        oled.text(str(msg), 0, 40)
        oled.show()
        print("RSSI :", sx.getRSSI(), "SNR :", sx.getSNR())
    elif events & SX1262.TX_DONE:
        print('TX done.')
        oled.text(str(i), 0, 50)
        oled.show()


#sx = SX1262(spi_bus=1, clk=2, mosi=4, miso=3, cs=9, irq=6, rst=7, gpio=8)
sx = SX1262(spi_bus=1, clk=2, mosi=1, miso=0, cs=3, irq=10, rst=4, gpio=20)

# LoRa
#sx.begin(freq=868.0, bw=125.0, sf=9, cr=5, syncWord=0x12, power=22, currentLimit=100.0, preambleLength=8, implicit=False, implicitLen=0xFF, crcOn=True, txIq=False, rxIq=False, tcxoVoltage=0, useRegulatorLDO=False, blocking=True)
sx.begin(freq=868.0, bw=125.0, sf=9, cr=5, syncWord=0x12, power=22, currentLimit=100.0, preambleLength=8, implicit=False, implicitLen=0xFF, crcOn=True, txIq=False, rxIq=False, tcxoVoltage=1.8, useRegulatorLDO=False, blocking=True)


sx.setBlockingCallback(False, cb)

while True:
    sx.send(b'test')
    i += 1
    time.sleep(3)





