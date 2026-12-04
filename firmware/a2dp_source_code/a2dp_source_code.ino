#include "AudioTools.h"
#include "BluetoothA2DPSink.h"

#define DEVICE_NAME "ESP32_BT_SPEAKER"

#define I2S_BCLK 14
#define I2S_LRC  27
#define I2S_DOUT 22

I2SStream i2s;
BluetoothA2DPSink a2dp_sink(i2s);

void setup()
{
    Serial.begin(115200);
    delay(1500);

    Serial.println();
    Serial.println("====================================");
    Serial.println("TASK 6 - BT A2DP AUDIO");
    Serial.println("====================================");

    Serial.println("Starting I2S...");

    auto config = i2s.defaultConfig(TX_MODE);

    config.pin_bck = I2S_BCLK;
    config.pin_ws = I2S_LRC;
    config.pin_data = I2S_DOUT;
    config.sample_rate = 44100;

    i2s.begin(config);

    Serial.println("I2S initialized");

    Serial.println("Starting Bluetooth A2DP Sink...");

    a2dp_sink.start(DEVICE_NAME);

    Serial.println("Bluetooth A2DP Speaker READY");
    Serial.println(DEVICE_NAME);

    Serial.println();
    Serial.println("Waiting for Bluetooth connection...");
}

void loop()
{
    delay(1000);
}
