#include "ESP_I2S.h"
#include "ESP_SR.h"

#define I2S_PIN_BCK 6
#define I2S_PIN_WS  5
#define I2S_PIN_DIN 4

I2SClass i2s;

enum {
  SR_CMD_TURN_ON_THE_LIGHT,
  SR_CMD_TURN_OFF_THE_LIGHT,
};

static const sr_cmd_t sr_commands[] = {
  { SR_CMD_TURN_ON_THE_LIGHT, "Turn on the light,Switch on the light" },
  { SR_CMD_TURN_OFF_THE_LIGHT, "Turn off the light,Switch off the light,Go dark" },
};

void onSrEvent(sr_event_t event, int command_id, int phrase_id) {
  switch (event) {
    case SR_EVENT_WAKEWORD:
      Serial.println("WakeWord Detected!");
      break;
    case SR_EVENT_WAKEWORD_CHANNEL:
      Serial.println("Hi ESP OK - Je t'ecoute...");
      ESP_SR.setMode(SR_MODE_COMMAND);
      break;
    case SR_EVENT_TIMEOUT:
      Serial.println("Timeout");
      ESP_SR.setMode(SR_MODE_WAKEWORD);
      break;
    case SR_EVENT_COMMAND:
      if (command_id == SR_CMD_TURN_ON_THE_LIGHT) Serial.println(">>> ON");
      if (command_id == SR_CMD_TURN_OFF_THE_LIGHT) Serial.println(">>> OFF");
      ESP_SR.setMode(SR_MODE_COMMAND);
      break;
    default: break;
  }
}

void setup() {
  Serial.begin(115200);
  Serial.println("ESP-SR - Dis Hi ESP");

  i2s.setPins(I2S_PIN_BCK, I2S_PIN_WS, -1, I2S_PIN_DIN);
  i2s.setTimeout(1000);
  // ASTUCE INMP441 : on le declare en STEREO, meme si c'est un mono
  // Le canal gauche = ton micro, le droit = silence, ESP-SR est content avec "MM"
  if (!i2s.begin(I2S_MODE_STD, 16000, I2S_DATA_BIT_WIDTH_16BIT, I2S_SLOT_MODE_STEREO, I2S_STD_SLOT_LEFT)) {
    Serial.println("Erreur I2S");
    while (1);
  }

  ESP_SR.onEvent(onSrEvent);
  // 4 arguments seulement, PAS de SR_INPUT_FORMAT
  ESP_SR.begin(i2s, sr_commands, sizeof(sr_commands) / sizeof(sr_cmd_t), SR_CHANNELS_STEREO);
}

void loop() {
  delay(100);
}
