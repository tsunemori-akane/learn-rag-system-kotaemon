import gradio as gr

def update_scale(value):
    return f"当前缩放比例：{value:.0%}"

with gr.Blocks() as demo:
    slider = gr.Slider(minimum=0, maximum=1, step=0.05, value=0.5, label="缩放比例")
    output = gr.Textbox(label="提示")
    slider.change(fn=update_scale, inputs=slider, outputs=output)

demo.launch()
