
import serial
import time
import csv
from datetime import datetime
from pathlib import Path

# ==================================================
# ESP32 BLUETOOTH A2DP AUTOMATION TEST
# ==================================================

COM_PORT = "COM13"
BAUD_RATE = 115200

LOG_WAIT = 25
RESET_WAIT = 2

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

# ==================================================
# REPORT FILES
# ==================================================

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

log_file = Path(f"a2dp_log_{timestamp}.txt")
csv_file = Path(f"a2dp_report_{timestamp}.csv")

received_lines = []
results = []


# ==================================================
# RECORD TEST RESULTS
# ==================================================

def record_result(test_name, status, details):
    results.append([test_name, status, details])
    print(f"[{status}] {test_name}: {details}")


# ==================================================
# SAVE CSV REPORT
# ==================================================

def save_report():
    with open(
        csv_file, "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.writer(file)
        writer.writerow(["Test Case", "Status", "Details"])
        writer.writerows(results)

    passed = sum(row[1] == "PASS" for row in results)
    failed = sum(row[1] == "FAIL" for row in results)
    unverified = sum(
        row[1] == "NOT VERIFIED" for row in results
    )

    print("\n======================================")
    print("             TEST SUMMARY")
    print("======================================")
    print(f"Passed      : {passed}")
    print(f"Failed      : {failed}")
    print(f"Not verified: {unverified}")
    print(f"Total       : {len(results)}")


# ==================================================
# SERIAL LOG CAPTURE
# ==================================================

def capture_serial_logs(esp):
    print("\nWaiting for ESP32 startup logs...")
    print("Press the ESP32 EN/RESET button now if needed.")
    print(f"Capturing logs for {LOG_WAIT} seconds...\n")

    start = time.monotonic()

    while time.monotonic() - start < LOG_WAIT:
        raw_line = esp.readline()

        if not raw_line:
            continue

        line = raw_line.decode(
            "utf-8", errors="replace"
        ).strip()

        if line:
            received_lines.append(line)
            print("ESP32 >", line)


# ==================================================
# VERIFY STARTUP MESSAGES
# ==================================================

def check_startup_messages():
    all_logs = "\n".join(received_lines)

    print("\n--- STARTUP LOG TESTS ---")

    for message in EXPECTED_MESSAGES:
        if message in all_logs:
            record_result(
                f"Startup log: {message}",
                "PASS",
                "Expected message captured"
            )
        else:
            record_result(
                f"Startup log: {message}",
                "FAIL",
                "Expected message not captured"
            )


# ==================================================
# CHECK CRASH LOGS
# ==================================================

def check_crash_logs():
    errors = [
        line for line in received_lines
        if any(
            marker.lower() in line.lower()
            for marker in CRASH_MARKERS
        )
    ]

    if errors:
        record_result(
            "Recognized crash log check",
            "FAIL",
            "; ".join(errors)
        )
    else:
        record_result(
            "Recognized crash log check",
            "PASS",
            "No recognized crash messages captured"
        )


# ==================================================
# MANUAL AUDIO VERIFICATION
# ==================================================

def test_speaker_audio():
    print("\n--- BLUETOOTH AUDIO TEST ---")
    print("1. Connect your phone to ESP32_BT_SPEAKER.")
    print("2. Play music for at least 10 seconds.")
    print("3. Check the physical speaker output.")

    answer = input(
        "Is clear audio coming from the speaker? (y/n): "
    ).strip().lower()

    if answer == "y":
        record_result(
            "Speaker audio",
            "PASS",
            "User confirmed audible output"
        )
    elif answer == "n":
        record_result(
            "Speaker audio",
            "FAIL",
            "User reported no clear audio"
        )
    else:
        record_result(
            "Speaker audio",
            "NOT VERIFIED",
            "No valid response received"
        )


# ==================================================
# MAIN TEST FUNCTION
# ==================================================

def main():
    print("\n======================================")
    print(" ESP32 BLUETOOTH A2DP AUTOMATION")
    print("======================================")

    # TEST 1: SERIAL CONNECTION
    try:
        esp = serial.Serial(
            port=COM_PORT,
            baudrate=BAUD_RATE,
            timeout=0.2
        )

        record_result(
            "Serial connection",
            "PASS",
            f"{COM_PORT} opened at {BAUD_RATE} baud"
        )

    except (serial.SerialException, OSError) as error:
        record_result(
            "Serial connection",
            "FAIL",
            str(error)
        )
        save_report()
        return

    try:
        # Allow the board's USB serial reset to settle.
        time.sleep(RESET_WAIT)

        # Do not clear the input buffer here:
        # startup logs may already have arrived.
        capture_serial_logs(esp)

        # Save captured serial output.
        with open(
            log_file, "w", encoding="utf-8"
        ) as file:
            file.write("\n".join(received_lines))

        # Run automated log checks.
        check_startup_messages()
        check_crash_logs()

        # Ask the user to verify physical audio.
        test_speaker_audio()

    except KeyboardInterrupt:
        print("\nTest interrupted by user.")

    finally:
        esp.close()
        save_report()

        print(f"\nSerial log: {log_file.resolve()}")
        print(f"CSV report: {csv_file.resolve()}")


# ==================================================
# ENTRY POINT
# ==================================================

if __name__ == "__main__":
    main()