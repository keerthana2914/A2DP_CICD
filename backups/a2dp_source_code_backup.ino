#include <Arduino.h>
#include "BluetoothA2DPSink.h"

// ==================================================
// ESP32 BLUETOOTH A2DP AUDIO
// ==================================================

#define DEVICE_NAME "ESP32_BT_SPEAKER"

// ==================================================
// I2S PINS - MAX98357A
// ==================================================

#define I2S_BCLK 14
#define I2S_LRC  27
#define I2S_DOUT 22

// ==================================================
// BLUETOOTH A2DP SINK
// ==================================================

BluetoothA2DPSink a2dp_sink;


// ==================================================
// I2S PIN CONFIGURATION
// ==================================================

i2s_pin_config_t i2s_pins = {
    .bck_io_num = I2S_BCLK,
    .ws_io_num = I2S_LRC,
    .data_out_num = I2S_DOUT,
    .data_in_num = I2S_PIN_NO_CHANGE,
    .mck_io_num = I2S_PIN_NO_CHANGE
};


// ==================================================
// SETUP
// ==================================================

void setup()
{
    Serial.begin(115200);

    delay(1500);

    Serial.println();
    Serial.println("====================================");
    Serial.println("TASK 6 - BT A2DP AUDIO");
    Serial.println("====================================");

    // ------------------------------------------------
    // I2S INITIALIZATION
    // ------------------------------------------------

    Serial.println("Starting I2S...");

    a2dp_sink.set_pin_config(i2s_pins);

    Serial.println("I2S initialized");

    // ------------------------------------------------
    // BLUETOOTH INITIALIZATION
    // ------------------------------------------------

    Serial.println("Starting Bluetooth A2DP Sink...");

    // Start Bluetooth audio receiver
    a2dp_sink.start(DEVICE_NAME);

    Serial.println("Bluetooth A2DP Speaker READY");

    Serial.println(DEVICE_NAME);

    Serial.println();
    Serial.println("Waiting for Bluetooth connection...");
}


// ==================================================
// LOOP
// ==================================================

void loop()
{
    // A2DP library handles Bluetooth audio
    // streaming in the background.

    delay(1000);
}