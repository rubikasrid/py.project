import gradio as gr
import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for i in range(int(length)))
    return password

with gr.Blocks() as demo:
    gr.Markdown("# 🔐 Random Password Generator")

    length = gr.Slider(4, 20, value=10, label="Password Length")
    generate_btn = gr.Button("Generate Password")
    output = gr.Textbox(label="Generated Password")

    generate_btn.click(generate_password, inputs=length, outputs=output)

demo.launch()