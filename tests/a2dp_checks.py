DEVICE_NAME = "ESP32_BT_SPEAKER"

EXPECTED_MESSAGES = [
    "TASK 6 - BT A2DP AUDIO",
    "Starting I2S...",
    "I2S initialized",
    "Starting Bluetooth A2DP Sink...",
    "Bluetooth A2DP Speaker READY",
    DEVICE_NAME,
]

CRASH_MARKERS = [
    "Guru Meditation",
    "assert failed",
    "abort() was called",
]


def check_startup_messages(log_text):
    missing_messages = []

    for message in EXPECTED_MESSAGES:
        if message not in log_text:
            missing_messages.append(message)

    return missing_messages


def find_crash_messages(log_text):
    errors = []

    for line in log_text.splitlines():
        for marker in CRASH_MARKERS:
            if marker.lower() in line.lower():
                errors.append(line)
                break

    return errors
