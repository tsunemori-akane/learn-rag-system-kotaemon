import gradio as gr

def chat(message, history):
    history.append((message, f"你说的是：{message}"))
    return "", history

with gr.Blocks() as demo:
    chatbot = gr.Chatbot(label="对话窗口")
    msg = gr.Textbox(label="输入")
    state = gr.State([])
    msg.submit(chat, [msg, state], [msg, state])

demo.launch()
