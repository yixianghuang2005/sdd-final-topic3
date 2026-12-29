from service import rewrite


def test_ai_failure():
    def fake_ai(text, tone):
        raise RuntimeError("模擬呼叫失敗")

    result = rewrite("甲" * 50, "正式", fake_ai)
    assert result == ("AI 暫時無法回應，請稍後再試。", "", [])


def test_missing_marker():
    def fake_ai(text, tone):
        return "這是沒有標記的回覆\n建議：分段"

    result = rewrite("甲" * 50, "正式", fake_ai)
    assert result == ("AI 回覆格式不正確，請再試一次。", "", [])