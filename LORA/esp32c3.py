# lib micropySX126X télécharger les 3 fichers sx1262 sx126x _sx126x
# changer la ligne sx = SX1262(spi_bus=1, clk=7, mosi=9, miso=8, cs=5, irq=2, rst=3, gpio=4) pour esp32S3
# currentLimit=140.0 pour XIAO

from sx1262 import SX1262
import time

def cb(events):
    if events & SX1262.RX_DONE:
        msg, err = sx.recv()
        error = SX1262.STATUS[err]
        print('Receive: {}, {}'.format(msg, error))
        print("RSSI :", sx.getRSSI(), "SNR :", sx.getSNR())
    elif events & SX1262.TX_DONE:
        print('TX done.')


sx = SX1262(spi_bus=1, clk=2, mosi=4, miso=3, cs=9, irq=6, rst=7, gpio=8)

# LoRa
sx.begin(freq=868.0, bw=125.0, sf=9, cr=5, syncWord=0x12, power=22, currentLimit=100.0, preambleLength=8, implicit=False, implicitLen=0xFF, crcOn=True, txIq=False, rxIq=False, tcxoVoltage=1.8, useRegulatorLDO=False, blocking=True)

sx.setBlockingCallback(False, cb)

while True:
    sx.send(b'Ping')
    time.sleep(10)

