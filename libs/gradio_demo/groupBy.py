import gradio as gr
import numpy as np
from PIL import Image

# ---------- 模拟模型层，实际开发中替换为真实推理函数 ----------
class FakeClassifier:
    def __init__(self, version="v1"):
        self.version = version

    def predict(self, image):
        h, w = image.shape[:2]
        mean_color = image.mean(axis=(0, 1))
        result = {
            "猫": float(np.clip(mean_color[2] * 0.01 + 0.2, 0, 1)),
            "狗": float(np.clip(mean_color[1] * 0.01 + 0.3, 0, 1)),
            "鸟": float(np.clip(mean_color[0] * 0.01 + 0.5, 0, 1)),
        }
        return result

    def visualize(self, image, result):
        return image
# ----------------------------------------------------------------

models = {
    "v1": FakeClassifier("v1"),
    "v2": FakeClassifier("v2"),
}

def predict_image(image, version, threshold):
    if image is None:
        raise gr.Error("请先上传图片")

    model = models[version]
    result = model.predict(image)

    filtered = {k: v for k, v in result.items() if v >= threshold}
    if not filtered:
        filtered = {k: v for k, v in sorted(result.items(), key=lambda x: x[1], reverse=True)[:1]}

    sorted_result = sorted(filtered.items(), key=lambda x: x[1], reverse=True)
    labels = {k: round(v, 3) for k, v in sorted_result}
    vis_img = model.visualize(image, result)

    return labels, vis_img

with gr.Blocks(title="图像分类演示系统") as demo:
    gr.Markdown("## 图片分类演示：支持多版本切换、动态阈值")

    with gr.Row():
        with gr.Column(scale=1):
            input_image = gr.Image(
                sources=["upload", "webcam"],
                type="numpy",
                label="输入区域",
                height=300
            )
            version_selector = gr.Dropdown(
                choices=["v1", "v2"],
                value="v1",
                label="模型版本"
            )
            threshold_slider = gr.Slider(
                minimum=0.1,
                maximum=0.9,
                value=0.4,
                step=0.05,
                label="置信度阈值"
            )
            run_button = gr.Button("开始识别", variant="primary")

        with gr.Column(scale=2):
            label_output = gr.Label(label="分类结果")
            vis_output = gr.Image(label="可视化结果", height=300)

    info_text = gr.Markdown("提示：调整阈值时，低于阈值的类别会被过滤掉。")

    run_button.click(
        predict_image,
        inputs=[input_image, version_selector, threshold_slider],
        outputs=[label_output, vis_output]
    )

    version_selector.change(
        lambda v: f"当前模型版本：{v}",
        version_selector,
        info_text
    )

if __name__ == "__main__":
    demo.queue()
    demo.launch()
