from service import rewrite


def test_warning_threshold():
    for n in (75, 76):
        def fake_ai(text, tone):
            return "改寫：" + "乙" * n + "\n建議：分段"

        msg, body, ideas = rewrite("甲 \n" * 50, "正式", fake_ai)

        expected = f"改寫完成，共 {n} 字。"
        if n == 76:
            expected += "改寫後比原文長很多，請確認內容。"
        assert msg == expected + "送出前請再自己讀一遍。"
        assert body == "乙" * n
        assert ideas == ["分段"]