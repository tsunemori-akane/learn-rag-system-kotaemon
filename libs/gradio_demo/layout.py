import gradio as gr

def inference(image, mode, k):
    return image

with gr.Blocks(title="模型演示") as demo:
    gr.Markdown("# 这是一个相对完整的布局示例")
    with gr.Tab("主操作"):
        with gr.Row():
            with gr.Column(scale=1):
                input_image = gr.Image(sources=["upload", "webcam"], label="输入图片")
                mode_choice = gr.Dropdown(["普通模式", "增强模式", "快速模式"], label="处理模式")
                k_value = gr.Slider(1, 10, value=3, label="强度")
                run_button = gr.Button("运行", variant="primary")
            with gr.Column(scale=2):
                output_image = gr.Image(label="输出结果")
        run_button.click(inference, [input_image, mode_choice, k_value], output_image)
    with gr.Tab("高级参数"):
        with gr.Accordion("更多设置", open=False):
            threshold = gr.Slider(0.1, 0.9, value=0.5, label="置信度阈值")
            show_detail = gr.Checkbox(value=True, label="显示细节")

demo.launch()
