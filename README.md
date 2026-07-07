# 🤖 AI Interview Coach

An AI-powered interview coach built using Qwen2.5-7B 
open-source LLM, FastAPI, and Gradio.

## Tech Stack
- Python
- Qwen2.5-7B (HuggingFace)
- 4-bit Quantization
- FastAPI
- Pydantic
- Gradio
- ngrok

## Architecture
User Input (Topic)
    ↓
Gradio UI
    ↓
FastAPI REST API
    ↓
Qwen2.5-7B LLM (4-bit quantized)
    ↓
3 Interview Questions Generated

## How to Run

1. Install dependencies:
pip install -r requirements.txt

2. Run the FastAPI server:
python app.py

3. Run the Gradio UI:
python gradio_ui.py

## Author
Vijay Kumar Bommasani
SAP ABAP Consultant | GenAI Engineer