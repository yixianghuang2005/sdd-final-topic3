"""驗證輸入、整理 AI 回覆並產生畫面需要的訊息。"""

from collections.abc import Callable

from config import MAX_LENGTH, MIN_LENGTH, SUGGESTION_LIMIT, TONES


def count_chars(text: str) -> int:
    """計算不含空白、定位字元與換行的字數。"""
    return len("".join(text.split()))


def parse_response(reply: str) -> tuple[str, list[str]] | None:
    """只將第一條建議之前的內容當作正文，保留正文中的分段。"""
    if not isinstance(reply, str):
        return None
    _, marker, content = reply.partition("改寫：")
    if not marker:
        return None

    paragraphs = []
    suggestions = []
    in_suggestions = False
    for line in content.splitlines():
        stripped = line.strip()
        if stripped.startswith("建議："):
            in_suggestions = True
            idea = stripped.removeprefix("建議：").strip()
            if idea:
                suggestions.append(idea)
        elif not in_suggestions:
            paragraphs.append(line)

    body = "\n".join(paragraphs).strip()
    if not body:
        return None
    return body, suggestions[:SUGGESTION_LIMIT]


def rewrite(
    text: str, tone: str, ai: Callable[[str, str], str]
) -> tuple[str, str, list[str]]:
    """回傳狀態、改寫全文及建議。失敗時清空前一次的結果。"""
    original_count = count_chars(text or "")
    if original_count == 0:
        return "請先貼上自傳內容。", "", []
    if original_count < MIN_LENGTH:
        return f"內容太短，請至少寫 {MIN_LENGTH} 字。", "", []
    if original_count > MAX_LENGTH:
        return f"內容太長，請在 {MAX_LENGTH} 字以內。", "", []
    if tone not in TONES:
        return "請選擇語氣。", "", []

    try:
        reply = ai(text, tone)
    except Exception:
        return "AI 暫時無法回應，請稍後再試。", "", []

    parsed = parse_response(reply)
    if parsed is None:
        return "AI 回覆格式不正確，請再試一次。", "", []

    body, suggestions = parsed
    n = count_chars(body)
    message = f"改寫完成，共 {n} 字。"
    if n > original_count * 1.5:
        message += "改寫後比原文長很多，請確認內容。"
    message += "送出前請再自己讀一遍。"
    return message, body, suggestions
