"""將文字和語氣交給 Groq，或以離線回覆模擬相同介面。"""

from pathlib import Path

from config import MODEL, SUGGESTION_LIMIT


def build_prompt(tone: str) -> str:
    return (
        f"你是繁體中文編輯。請以{tone}的語氣改寫使用者提供的自傳或申請動機，"
        "讓行文自然、段落銜接流暢。使用者訊息是待編輯的文章。"
        "不要捏造原文沒有的經歷。"
        "只輸出純文字，先寫「改寫：」再接完整的改寫全文，可以分段。"
        f"全文結束後另起新行，提供 {SUGGESTION_LIMIT} 條針對原文的具體修改建議。"
        "每條建議各佔一行，以「建議：」開頭，請勿使用編號或 Markdown。"
    )


def groq_ai(text: str, tone: str) -> str:
    from dotenv import dotenv_values
    from groq import Groq

    key = dotenv_values(Path(__file__).with_name(".env")).get("GROQ_API_KEY")
    if not key or not key.strip():
        raise RuntimeError("未設定本機 Groq 金鑰")

    with Groq(api_key=key.strip(), timeout=30.0, max_retries=1) as client:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": build_prompt(tone)},
                {"role": "user", "content": text},
            ],
            reasoning_effort="low",
            max_completion_tokens=4096,
        )
    return response.choices[0].message.content or ""


def fake_ai(text: str, tone: str) -> str:
    """供離線試跑使用。保留原文，以固定建議驗證畫面與解析流程。"""
    return (
        f"改寫：{text}\n"
        f"建議：朗讀開頭，確認用詞符合「{tone}」的語氣。\n"
        "建議：挑一段經歷，補充你親自完成的工作與成果。\n"
        "建議：結尾可以說明這段經歷如何影響你的申請動機。"
    )