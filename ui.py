"""Gradio 自傳編輯畫面。"""

import argparse
from pathlib import Path

import gradio as gr

from ai_client import fake_ai, groq_ai
from config import MAX_LENGTH, MIN_LENGTH, TONES
from service import rewrite


TITLE = "AI 自傳修飾小幫手"
CSS = """
.gradio-container { max-width: 1080px !important; margin: auto; }
#heading { border-bottom: 2px solid #0d9488; padding: 16px 0; margin-bottom: 8px; }
#heading h1 { font-size: clamp(23px, 4vw, 31px); margin: 0; }
#mode { align-self: center; text-align: right; color: var(--body-text-color-subdued); }
#editor textarea { font-size: 16px; line-height: 1.7; }
#status textarea { font-weight: 600; }
"""


def create_app(ai):
    def handle(text, tone):
        message, body, ideas = rewrite(text, tone, ai)
        suggestions = "\n".join(f"{i}. {idea}" for i, idea in enumerate(ideas, 1))
        return message, body, suggestions

    with gr.Blocks(title=TITLE, analytics_enabled=False) as app:
        gr.Markdown(f"請貼上 {MIN_LENGTH}～{MAX_LENGTH} 字的自傳或申請動機，選擇語氣後按「開始改寫」。")
        
        with gr.Row(elem_id="heading"):
            gr.Markdown(f"# {TITLE}", scale=3)
            mode = "離線示範 · 假 AI" if ai is fake_ai else "Groq · 線上改寫"
            gr.Markdown(mode, elem_id="mode", scale=1)

        with gr.Row(elem_id="editor"):
            with gr.Column(min_width=300):
                original = gr.Textbox(
                    label="原文",
                    placeholder="自傳或申請動機",
                    info=f"{MIN_LENGTH}～{MAX_LENGTH} 字，空白與換行不計。",
                    lines=11,
                    max_lines=20,
                )
                tone = gr.Dropdown(
                    label="語氣", choices=TONES, value=TONES[0], filterable=False
                )
                submit = gr.Button("開始改寫", variant="primary", size="lg")
            with gr.Column(min_width=300):
                status = gr.Textbox(
                    label="狀態", interactive=False, elem_id="status", lines=1,
                    placeholder="等待改寫",
                )
                result = gr.Textbox(
                    label="改寫結果", interactive=False, lines=8, max_lines=20,
                    buttons=["copy"],
                )
                suggestions = gr.Textbox(
                    label="修改建議", interactive=False, lines=4, max_lines=12
                )
        submit.click(
            handle, inputs=[original, tone], outputs=[status, result, suggestions],
            api_name="rewrite",
        )
    return app


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=TITLE)
    parser.add_argument("--fake", action="store_true", help="使用離線假 AI")
    args = parser.parse_args()
    app = create_app(fake_ai if args.fake else groq_ai)
    app.launch(
        theme=gr.themes.Soft(
            primary_hue="teal", neutral_hue="slate", font=["system-ui", "sans-serif"]
        ),
        css=CSS,
        share=False,
        run_history=False,
        footer_links=[],
        blocked_paths=[str(Path(__file__).with_name(".env").resolve())],
    )
