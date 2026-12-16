import pytest

from working import convert


def test_optional_minutes():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:07 AM to 5 PM") == "09:07 to 17:00"
    assert convert("9 AM to 5:45 PM") == "09:00 to 17:45"
    assert convert("9:07 AM to 5:45 PM") == "09:07 to 17:45"


def test_midnight_noon_and_overnight():
    assert convert("12:15 AM to 12:30 PM") == "00:15 to 12:30"
    assert convert("5 PM to 9 AM") == "17:00 to 09:00"
    assert convert("1 PM to 11 PM") == "13:00 to 23:00"


def test_invalid_times():
    for value in ("9:60 AM to 5 PM", "9 AM to 5:60 PM", "13 AM to 5 PM", "9 AM to 0 PM"):
        with pytest.raises(ValueError):
            convert(value)


def test_invalid_format():
    for value in ("9 AM - 5 PM", "9AM to 5PM", "9:5 AM to 5 PM", "9 am to 5 pm",
                  "9 AM to 5 PM extra", "9:00 to 17:00"):
        with pytest.raises(ValueError):
            convert(value)
