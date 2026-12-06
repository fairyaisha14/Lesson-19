





import gradio as gr
from spam_shield import THRESHOLD, classify, explain, spam_score


def check(message):
    

    flagged = ", ".join(explain(message))
    return classify(message), spam_score(message), flagged


demo = gr.Interface(
    fn=check,
    inputs=gr.Textbox(lines=3, label="Paste a message"),
    outpost=[
        gr.Textbox(label="Verdict"),
        gr.
    ]
)