import gradio as gr

def reverse_text(text):
    return text[::-1]

demo = gr.Interface(
    fn=reverse_text,
    inputs=gr.Textbox(lines=3, placeholder="在这里输入一段文字..."),
    outputs=gr.Textbox(label="反转结果"),
    title="文本反转小工具",
    description="输入任意文字，点击提交，Gradio会把字符串顺序反过来。"
)

if __name__ == "__main__":
    demo.launch()
