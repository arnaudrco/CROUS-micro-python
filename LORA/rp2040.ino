#include <SPI.h>
#include <RadioLib.h>

// --- Cas 2 : module générique sur XIAO RP2040 ---
#define LORA_SCK   2
#define LORA_MOSI  3
#define LORA_MISO  4
#define LORA_NSS   1
#define LORA_BUSY  0
#define LORA_RST   27
#define LORA_DIO1  28

SX1262 radio = new Module(LORA_NSS, LORA_DIO1, LORA_RST, LORA_BUSY);

void setup() {
  Serial.begin(115200);
  delay(2000);

  // RP2040 : setters séparés, PUIS begin()
  SPI.setSCK(LORA_SCK);
  SPI.setTX(LORA_MOSI);
  SPI.setRX(LORA_MISO);
  SPI.begin();

  int state = radio.begin(868.0);   // 868 MHz EU
  if (state != RADIOLIB_ERR_NONE) {
    Serial.printf("Init échouée : %d\n", state);
    while (true) delay(1000);
  }
  radio.setBandwidth(125.0);
  radio.setSpreadingFactor(9);
  radio.setCodingRate(7);
  radio.setSyncWord(0x12);          // 0x12 = LoRa P2P privé
  radio.setOutputPower(14);
  Serial.println("SX1262 prêt");
}

void loop() {
  int state = radio.transmit("hello");
  Serial.println(state == RADIOLIB_ERR_NONE ? "TX OK" : "TX KO");
  delay(5000);
}
