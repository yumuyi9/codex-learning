from numb3rs import validate


def test_valid_addresses():
    for address in ("0.0.0.0", "127.0.0.1", "1.20.199.250", "255.255.255.255"):
        assert validate(address) is True


def test_every_octet_is_checked():
    # 把超出范围的数字分别放在四个位置。
    for address in ("256.1.1.1", "1.256.1.1", "1.1.256.1", "1.1.1.256"):
        assert validate(address) is False


def test_invalid_format():
    for address in ("1.2.3", "1.2.3.4.5", "1.2..4", "1x2x3x4", "-1.2.3.4",
                    "1.2.3.1000", "label 1.2.3.4", "1.2.3.4 ", "cat", "::1"):
        assert validate(address) is False
