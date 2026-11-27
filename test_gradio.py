import gradio as gr
def show_kw(kw):
    return f"Selected System Size: {kw} kW"
demo = gr.Interface(fn=show_kw, inputs=gr.Slider(1, 20, value=5), outputs="text", title="Solar Test - Gradio")
demo.launch()