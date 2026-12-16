from um import count


def test_punctuation():
    assert count("um?") == 1
    assert count("(um), um...") == 2


def test_case_and_repetition():
    assert count("Um UM uM um") == 4
    assert count("um um") == 2


def test_only_complete_words():
    assert count("album, yummy, umbrella") == 0
    assert count("Um, that's a yummy album.") == 1
    assert count("") == 0
