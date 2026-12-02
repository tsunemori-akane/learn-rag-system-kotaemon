import gradio as gr
from rag_pages.chat import ChatPage

def render():
    app = Pages(None)
    with gr.Blocks() as demo:
        ChatPage(app)
    return demo

class Pages:
    def __init__(self, app):
        self._app = app

__all__ = ["Pages", "render"]