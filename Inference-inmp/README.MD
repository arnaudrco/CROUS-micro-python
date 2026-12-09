# Inference


Il existe des micros intelligents ; nous allons fabriquer les nôtres ; maquette avec INMP441 avec esp32s3 

<img width="394" height="348" alt="image" src="https://github.com/user-attachments/assets/6eac799a-9551-4c55-87d6-a78f9eb5721b" />


## test micro seul

#define I2S_WS 5
#define I2S_SD 4
#define I2S_SCK 6

-2
4
15
13
15
1
15
23
22
10
11
19


<img width="521" height="399" alt="image" src="https://github.com/user-attachments/assets/908906e4-1f75-429f-ba09-3095fedf3ee9" />
 
## Minimal example of multi-impulse inference with Arduino IDE and ESP-EYE

Place this folder to your Arduino libraries folder.

Restart the Arduino IDE.

Find the folder name in Examples. There choose esp32_multi_impulse example.

Choose ESP32 Wrover Module as your board, then upload the sketch.

Say ON to start FOMO inference and OFF to stop it.

**NOTE:** Keyword spotting model might need some more training - or decreasing slice size.
