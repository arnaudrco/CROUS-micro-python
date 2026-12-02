# Nœud LoRa 868 MHz : ESP32-C3 SuperMini + NiceRF CC68-C1 (LLCC68)

Évolution 868 MHz du montage 433 MHz (Ra-02). Projet KiCad au format 7, qui s'ouvre directement dans KiCad 8 et 9.

## Contenu

| Fichier | Rôle |
|---|---|
| `lora868_esp32c3.kicad_pro` | Projet à ouvrir dans KiCad |
| `lora868_esp32c3.kicad_sch` | Schéma |
| `lora868_esp32c3.kicad_pcb` | PCB 2 couches routé, plans de masse sur les deux faces |
| `lora868_esp32c3.kicad_dru` | Règle DRC autorisant les pastilles du SMA au ras du bord |
| `lora_board.kicad_sym` / `lora_board.pretty/` | Symboles et empreintes ESP32-C3 SuperMini et NiceRF CC68-C1 |
| `fabrication/lora868_esp32c3_gerbers.zip` | Gerbers et perçages pour JLCPCB / PCBWay (FR4 **1,6 mm**, 2 couches) |
| `fabrication/nomenclature_BOM.csv` | Nomenclature |
| `docs/` | Schéma et PCB en PDF, aperçus PNG |

## Ce qui change par rapport à la version 433 MHz

- **Module radio** : NiceRF CC68-C1 (LLCC68), 16 × 16 mm, 16 demi-trous au pas de 2 mm. L'empreinte est tirée du plan coté NiceRF.
- **Antenne** : le CC68-C1 n'a pas de connecteur IPEX. Sa broche ANT (9) est reliée à un **connecteur SMA sur le bord droit**, opposé à l'USB-C (J3), par une ligne coplanaire 50 Ω, courte et droite : piste de 1,5 mm, fente de 0,3 mm de chaque côté, plan de masse dessous, vias de couture.
- **Signaux** : la famille LLCC68/SX126x utilise **BUSY** et **DIO1** (au lieu de DIO0/DIO1 pour le SX1278). D'où une nouvelle affectation des GPIO, choisie pour un routage sans croisement.
- **ESP32-C3 SuperMini** : même empreinte que la version précédente, à **monter côté Bot** (sous la carte, composants vers le bas).
- **Ceinture de vias GND** au pas de 5,08 mm tout autour de la carte (33 vias, placés partout où la place est libre), qui relient les plans de masse des deux faces.
- Carte : 54 × 39,5 mm, 4 trous M3. DRC : 0 erreur, 0 pastille non connectée. Netlist PCB identique au schéma.

## Affectation des broches

| Fonction | GPIO ESP32-C3 | CC68-C1 / connecteur |
|---|---|---|
| SPI SCK | GPIO2 | SCK (4) |
| SPI MISO | GPIO0 | MISO (2) |
| SPI MOSI | GPIO1 | MOSI (3) |
| SPI NSS | GPIO3 | NSS (5) |
| NRESET | GPIO4 | NRESET (6) |
| BUSY | GPIO20 | BUSY (16) |
| DIO1 (IRQ) | GPIO10 | DIO1 (15) |
| I2C SDA | GPIO7 | J1/J2 broche 4 |
| I2C SCL | GPIO6 | J1/J2 broche 3 |
| Libres | GPIO5, GPIO8 (LED), GPIO9 (BOOT), GPIO21 (TX) | — |

Connecteurs I2C J1 (écran) et J2 (capteur) : **1 = GND, 2 = 3V3, 3 = SCL, 4 = SDA**.

## Exemple de code (Arduino + RadioLib)

```cpp
#include <SPI.h>
#include <Wire.h>
#include <RadioLib.h>

// NSS, DIO1, NRESET, BUSY
LLCC68 radio = new Module(3, 10, 4, 20);

void setup() {
  Serial.begin(115200);                 // activer "USB CDC On Boot"
  SPI.begin(2 /*SCK*/, 0 /*MISO*/, 1 /*MOSI*/, 3 /*NSS*/);
  Wire.begin(7 /*SDA*/, 6 /*SCL*/);
  // 868.1 MHz, BW 125 kHz, SF9, CR 4/7, sync privé, 14 dBm, préambule 8,
  // tcxoVoltage = 0 : le CC68-C1 standard a un quartz, pas de TCXO
  int st = radio.begin(868.1, 125.0, 9, 7, RADIOLIB_SX126X_SYNC_WORD_PRIVATE, 14, 8, 0);
  radio.setDio2AsRfSwitch(true);        // commutateur RF interne du module
  Serial.println(st == RADIOLIB_ERR_NONE ? "LoRa OK" : "LoRa erreur " + String(st));
}
void loop() {}
```

## Points d'attention

- **Ne jamais émettre sans antenne 868 MHz** sur le SMA.
- **TCXO** : le CC68-C1 standard utilise un quartz. Avec RadioLib, passez `tcxoVoltage = 0`, sinon `begin()` échoue. Les versions TCXO sur commande pilotent le TCXO par DIO3 (non relié ici).
- **Commutateur RF** : NiceRF indique qu'il est intégré et piloté par le LLCC68. Si l'émission ne marche pas, vérifiez `setDio2AsRfSwitch(true)`.
- **Limites du LLCC68** : contrairement au SX1262 ou au SX1278, il ne descend pas à SF10–SF12 en 125 kHz (SF5–SF9 seulement à 125 kHz). La portée maximale est donc un peu plus faible, et la compatibilité LoRaWAN EU868 est partielle (pas de SF10–SF12).
- **Réglementation (Europe)** : sur 868,0–868,6 MHz, 25 mW ERP max (≈ 14 dBm) et 1 % de temps d'émission. Le LLCC68 peut monter à 22 dBm : limitez la puissance dans le code.
- **Fabrication** : la ligne 50 Ω est calculée pour un FR4 de **1,6 mm** (standard JLCPCB/PCBWay). Avec une autre épaisseur, l'impédance change.
- **SMA** : empreinte Samtec SMA-J-P-X-ST-EM1, pour PCB de 1,6 mm. Un SMA « edge mount » équivalent convient si son brochage est compatible.
- R1/R2 (pull-ups 4,7 kΩ) : à ne pas monter si l'écran et le capteur ont déjà les leurs.
- Au premier ouverture dans KiCad 8/9, acceptez la conversion au nouveau format.
