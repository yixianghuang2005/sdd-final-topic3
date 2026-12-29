from unittest.mock import Mock

import pytest

from service import rewrite


@pytest.mark.parametrize("text, tone, expected", [
    ("", "正式", "請先貼上自傳內容。"),
    ("  \n\t", "正式", "請先貼上自傳內容。"),
    ("甲" * 49 + " \n", "正式", "內容太短，請至少寫 50 字。"),
    ("甲" * 801, "正式", "內容太長，請在 800 字以內。"),
    ("甲" * 50, "不存在的語氣", "請選擇語氣。"),
])
def test_invalid_input_skips_ai(text, tone, expected):
    fake_ai = Mock()
    assert rewrite(text, tone, fake_ai) == (expected, "", [])
    fake_ai.assert_not_called()


@pytest.mark.parametrize("n", [50, 800])
def test_valid_length_calls_ai(n):
    text = "甲" * n
    body = "乙" * n
    fake_ai = Mock(return_value=f"改寫：{body}\n建議：分段")

    result = rewrite(text, "正式", fake_ai)

    fake_ai.assert_called_once_with(text, "正式")
    expected = f"改寫完成，共 {n} 字。送出前請再自己讀一遍。"
    assert result == (expected, body, ["分段"])
