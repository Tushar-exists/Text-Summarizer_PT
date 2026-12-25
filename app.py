from functools import cache

import gradio as gr

MODEL = "sshleifer/distilbart-xsum-12-6"


@cache
def load():
    from transformers import pipeline

    return pipeline("summarization", model=MODEL)


def summarise(text: str) -> str:
    if not text.strip():
        return ""
    return load()(text, truncation=True)[0]["summary_text"]


def build() -> gr.Interface:
    return gr.Interface(
        summarise,
        gr.Textbox(label="Text", lines=10),
        gr.Textbox(label="Summary", lines=4),
        title="Text Summarizer",
        flagging_mode="never",
    )


if __name__ == "__main__":
    build().launch()
