from service import rewrite

ORIGINAL = "甲" * 50


def test_keeps_paragraphs_and_first_three_suggestions():
    def fake_ai(text, tone):
        return (
            "改寫：第一段內容。\n\n第二段內容。\n"
            "建議：一\n建議：二\n建議：三\n建議：四"
        )

    message, body, suggestions = rewrite(ORIGINAL, "熱情", fake_ai)

    assert message == "改寫完成，共 12 字。送出前請再自己讀一遍。"
    assert body == "第一段內容。\n\n第二段內容。"
    assert suggestions == ["一", "二", "三"]


def test_lists_only_available_suggestions():
    def fake_ai(text, tone):
        return "改寫：正文。\n建議：一\n建議：二"

    _, body, suggestions = rewrite(ORIGINAL, "熱情", fake_ai)

    assert body == "正文。"
    assert suggestions == ["一", "二"]
