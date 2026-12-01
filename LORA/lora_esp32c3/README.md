# Nœud LoRa ESP32-C3 SuperMini + Ra-02 (SX1278 433 MHz)


<img width="510" height="411" alt="image" src="https://github.com/user-attachments/assets/828ab00c-ccd2-4b7d-a4cd-72cbd67351db" />

la puce sx1278 

<img width="357" height="272" alt="image" src="https://github.com/user-attachments/assets/eb1d064e-a63b-4247-8992-b623ad978cb0" />

Projet KiCad (format KiCad 7, s'ouvre directement dans KiCad 8 et 9) : schéma + PCB 2 couches routé.

## Contenu

| Fichier | Rôle |
|---|---|
| `lora_esp32c3.kicad_pro` | Projet à ouvrir dans KiCad |
| `lora_esp32c3.kicad_sch` | Schéma |
| `lora_esp32c3.kicad_pcb` | PCB routé, plans de masse sur les 2 faces |
| `lora_board.kicad_sym` / `lora_board.pretty/` | Symbole et empreinte de l'ESP32-C3 SuperMini (bibliothèques du projet, déjà déclarées) |
| `fabrication/lora_esp32c3_gerbers.zip` | Gerbers + perçages, prêt pour JLCPCB / PCBWay |
| `fabrication/nomenclature_BOM.csv` | Nomenclature |
| `docs/` | Schéma et PCB en PDF, aperçus PNG |

## Carte

- 52 × 39,5 mm, 2 couches, 4 trous M3, pistes 0,3 mm (alimentation 0,5 mm), isolement 0,2 mm, vias 0,8/0,4 mm
- DRC : 0 erreur, 0 pastille non connectée. La netlist du PCB est identique à celle du schéma.
- Alimentation par l'USB-C du SuperMini (côté bord gauche de la carte) ; le Ra-02 et les connecteurs I2C sont alimentés par le 3V3 du régulateur du SuperMini.
- Pas de plan de masse sous l'antenne céramique du SuperMini (zone d'exclusion).

## Affectation des broches

Les GPIO ont été choisis pour obtenir un routage sans croisement (sur l'ESP32-C3, SPI et I2C peuvent aller sur n'importe quelle broche).

| Fonction | GPIO ESP32-C3 | Ra-02 / connecteur |
|---|---|---|
| SPI SCK | GPIO7 | SCK (12) |
| SPI MISO | GPIO8 | MISO (13) |
| SPI MOSI | GPIO9 | MOSI (14) |
| SPI NSS | GPIO10 | NSS (15) |
| RESET LoRa | GPIO0 | RESET (4) |
| DIO0 (IRQ) | GPIO1 | DIO0 (5) |
| DIO1 | GPIO3 | DIO1 (6) |
| I2C SDA | GPIO4 | J1/J2 broche 4 |
| I2C SCL | GPIO5 | J1/J2 broche 3 |
| Libres | GPIO2, GPIO6, GPIO20 (RX), GPIO21 (TX) | — |

Connecteurs J1 (écran) et J2 (capteur), branchés en parallèle sur le même bus : **1 = GND, 2 = 3V3, 3 = SCL, 4 = SDA** (même ordre que les écrans OLED SSD1306 0,96").

## Exemple de code (Arduino)

```cpp
#include <SPI.h>
#include <Wire.h>
#include <RadioLib.h>

SX1278 radio = new Module(10 /*NSS*/, 1 /*DIO0*/, 0 /*RST*/, 3 /*DIO1*/);

void setup() {
  Serial.begin(115200);              // activer "USB CDC On Boot"
  SPI.begin(7 /*SCK*/, 8 /*MISO*/, 9 /*MOSI*/, 10 /*NSS*/);
  Wire.begin(4 /*SDA*/, 5 /*SCL*/);
  int st = radio.begin(433.0);
  Serial.println(st == RADIOLIB_ERR_NONE ? "LoRa OK" : "LoRa erreur");
}
void loop() {}
```

Avec la bibliothèque `LoRa` de Sandeep Mistry : `SPI.begin(7, 8, 9, 10); LoRa.setPins(10, 0, 1); LoRa.begin(433E6);`

## Points d'attention

- **Ne jamais émettre sans antenne 433 MHz** branchée sur l'IPEX du Ra-02.
- GPIO8 porte la LED bleue du SuperMini : elle clignotera avec la ligne MISO (sans gêner). GPIO9 est relié au bouton BOOT : ne pas l'appuyer pendant les échanges SPI.
- R1/R2 (pull-ups 4,7 kΩ) : à ne pas monter si l'écran et le capteur ont déjà leurs propres pull-ups (cas de la plupart des modules).
- Empreinte du SuperMini : 2 × 8 broches au pas de 2,54 mm, rangées espacées de 15,24 mm, broche 1 = 5V côté USB. Le contour en sérigraphie est indicatif ; vérifiez avec votre module avant de commander.
- Le Ra-02 utilise l'empreinte officielle KiCad `RF_Module:Ai-Thinker-Ra-01-LoRa` (même gabarit que le Ra-01).
- Au premier ouverture dans KiCad 8/9, le fichier est converti au nouveau format : acceptez l'enregistrement.

  https://github.com/arnaudrco/CROUS-micro-python/wiki/LORA-pratique#pcb-pour-lora
