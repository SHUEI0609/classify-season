from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from transformers import BertForSequenceClassification, BertTokenizer
import torch
import uvicorn
import os
from contextlib import asynccontextmanager

# Global variables for model and mapping
model = None
tokenizer = None
id2season = {}

def load_model_and_infer_labels():
    global model, tokenizer, id2season
    model_path = "."  # Current directory
    
    print("Loading model and tokenizer...")
    try:
        model = BertForSequenceClassification.from_pretrained(model_path)
        tokenizer = BertTokenizer.from_pretrained(model_path)
        model.eval()
    except Exception as e:
        print(f"Failed to load model: {e}")
        # dummy fallback for testing if model missing
        return

    # Infer labels
    print("Inferring labels...")
    test_words = {
        "桜": "Spring",
        "スイカ": "Summer",
        "紅葉": "Autumn",
        "雪": "Winter"
    }

    label_votes = {i: {} for i in range(4)} # Assuming 4 labels 0-3

    for word, expected in test_words.items():
        inputs = tokenizer(word, return_tensors="pt")
        with torch.no_grad():
            outputs = model(**inputs)
            pred_id = torch.argmax(outputs.logits, dim=-1).item()
            
        print(f"Word: {word} ({expected}) -> Label {pred_id}")
        
        if expected not in label_votes[pred_id]:
            label_votes[pred_id][expected] = 0
        label_votes[pred_id][expected] += 1

    # Resolve mapping
    final_mapping = {}
    seasons = ["Spring", "Summer", "Autumn", "Winter"]
    used_seasons = set()

    # First pass: clear winners
    for label_id, votes in label_votes.items():
        if not votes: continue
        winner = max(votes, key=votes.get)
        final_mapping[label_id] = winner
        used_seasons.add(winner)
    
    # Fill gaps (heuristic fallback)
    # If we couldn't map, we just assign remaining seasons in order 0->3 or leave generic
    print(f"Inferred mapping: {final_mapping}")
    
    # Fallback if inference failed totally (e.g. untrainted model)
    if not final_mapping:
        final_mapping = {0: "Spring", 1: "Summer", 2: "Autumn", 3: "Winter"}
    
    id2season = final_mapping

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    load_model_and_infer_labels()
    yield
    # Shutdown

app = FastAPI(lifespan=lifespan)

app.mount("/static", StaticFiles(directory="static"), name="static")

class PredictRequest(BaseModel):
    text: str

@app.post("/predict")
async def predict(req: PredictRequest):
    global model, tokenizer, id2season
    
    if not model or not tokenizer:
        return JSONResponse(status_code=500, content={"error": "Model not loaded"})

    inputs = tokenizer(req.text, return_tensors="pt", padding=True, truncation=True, max_length=128)
    
    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        pred_id = torch.argmax(probs, dim=-1).item()
        confidence = probs[0][pred_id].item()

    season = id2season.get(pred_id, "Unknown")
    
    return {
        "season": season,
        "confidence": confidence,
        "label_id": pred_id
    }

@app.get("/")
async def root():
    return JSONResponse(content={"message": "Visit /static/index.html to use the app"})

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
