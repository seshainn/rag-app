import gradio as gr
css = """

body {
    background-color: #e5e7eb;
}
"""

with gr.Blocks(css=css) as demo:
    file = gr.File()
    upload_btn = gr.Button("Upload")
    ask_btn = gr.Button("Ask")

demo.launch()
