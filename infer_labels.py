import torch
from transformers import BertForSequenceClassification, BertTokenizer
import os

def infer():
    model_path = r"c:\Users\user\Music\Deep\season"
    
    print(f"Loading model from {model_path}...")
    try:
        model = BertForSequenceClassification.from_pretrained(model_path)
        tokenizer = BertTokenizer.from_pretrained(model_path)
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    # Typical seasonal words
    test_words = {
        "桜": "Spring",  # Sakura
        "スイカ": "Summer", # Watermelon
        "紅葉": "Autumn", # Autumn leaves
        "雪": "Winter"   # Snow
    }

    print("\nInference Results:")
    label_map = {}
    
    model.eval()
    with torch.no_grad():
        for word, expected_season in test_words.items():
            inputs = tokenizer(word, return_tensors="pt")
            outputs = model(**inputs)
            predictions = torch.argmax(outputs.logits, dim=-1)
            predicted_label_id = predictions.item()
            
            print(f"Word: {word} ({expected_season}) -> Label ID: {predicted_label_id}")
            
            # Simple heuristic voting could go here, but for now just print
            if predicted_label_id not in label_map:
                label_map[predicted_label_id] = []
            label_map[predicted_label_id].append(expected_season)

    print("\nSummary mapping (ID -> Potential Seasons):")
    for label_id, seasons in label_map.items():
        print(f"Label {label_id}: {seasons}")

if __name__ == "__main__":
    infer()
