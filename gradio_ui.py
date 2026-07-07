import gradio as gr
import requests

API_URL = "https://xxxx.ngrok-free.app/generate"

def interview_ai(topic):
    response = requests.post(
        API_URL,
        json={"prompt": topic}
    )
    return response.json()["response"]

demo = gr.Interface(
    fn=interview_ai,
    inputs=gr.Textbox(label="Enter Topic"),
    outputs=gr.Textbox(label="Interview Questions"),
    title="AI Interview Assistant"
)

demo.launch()