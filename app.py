# -----------------------------
# Imports
# -----------------------------
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
from pyngrok import ngrok
import nest_asyncio
import asyncio
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# Fix Colab event loop issue
nest_asyncio.apply()

# -----------------------------
# Load Qwen Model (4-bit)
# -----------------------------
model_name = "Qwen/Qwen2.5-7B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForCausalLM.from_pretrained(
    model_name,
    device_map="auto",
    load_in_4bit=True
)

model.eval()

# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI()

class PromptRequest(BaseModel):
    prompt: str

@app.post("/generate")
async def generate(req: PromptRequest):
    prompt = f"""
    You are an AI interview coach.
    Generate 3 technical interview questions about:
    {req.prompt}
    """
    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=150,
            temperature=0.7,
            do_sample=True
        )

    response = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return {"response": response}

# -----------------------------
# Start ngrok tunnel
# -----------------------------
ngrok.set_auth_token("YOUR_NGROK_TOKEN")
ngrok.kill()
public_url = ngrok.connect(8000)
print("Public URL:", public_url)

# -----------------------------
# Run FastAPI asynchronously
# -----------------------------
config = uvicorn.Config(app, host="0.0.0.0", port=8000)
server = uvicorn.Server(config)
asyncio.create_task(server.serve())