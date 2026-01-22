"""
Download and cache models offline during Docker build
"""
import os
from transformers import AutoTokenizer, AutoModel
from sentence_transformers import SentenceTransformer

# Model directory
MODEL_DIR = "/app/models"
os.makedirs(MODEL_DIR, exist_ok=True)

# Indonesian/Multilingual Sentence Transformer Model
print("Downloading Sentence Transformer model for Indonesian...")
sentence_model = SentenceTransformer(
    'sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2',
    cache_folder=MODEL_DIR
)
print("✓ Sentence Transformer model downloaded")

# Optional: Download specific tokenizer/model for Indonesian
print("Downloading Indonesian BERT model...")
model_name = "indobenchmark/indobert-base-p1"
tokenizer = AutoTokenizer.from_pretrained(
    model_name,
    cache_dir=MODEL_DIR
)
model = AutoModel.from_pretrained(
    model_name,
    cache_dir=MODEL_DIR
)
print("✓ Indonesian BERT model downloaded")

print("\n✅ All models cached successfully!")
print(f"Models saved to: {MODEL_DIR}")
