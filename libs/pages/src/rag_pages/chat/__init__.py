from rag_pages.app import BasePage
import gradio as gr

class ChatPage(BasePage):
    def __init__(self, app):
        self._app = app
        self.on_building_ui()
    def on_building_ui(self):
        with gr.Row():
            gr.Markdown('## RAG Chat')