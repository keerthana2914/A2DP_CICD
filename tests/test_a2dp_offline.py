from a2dp_checks import (
    check_startup_messages,
    find_crash_messages,
    EXPECTED_MESSAGES
)


def test_all_startup_messages_present():
    log_text = "\n".join(EXPECTED_MESSAGES)

    assert check_startup_messages(log_text) == []


def test_missing_startup_message_detected():
    log_text = "\n".join(EXPECTED_MESSAGES[:-1])

    missing = check_startup_messages(log_text)

    assert "ESP32_BT_SPEAKER" in missing


def test_no_crash_messages():
    log_text = "\n".join(EXPECTED_MESSAGES)

    assert find_crash_messages(log_text) == []


def test_guru_meditation_detected():
    log_text = "Guru Meditation Error: Core 1 panic"

    errors = find_crash_messages(log_text)

    assert len(errors) == 1


def test_crash_detection_case_insensitive():
    log_text = "ASSERT FAILED: example"

    assert find_crash_messages(log_text)
