from service import count_chars


def test_count_chars():
    assert count_chars("你 好\n世界") == 4