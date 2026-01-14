import os

class Config:
    # Path Model
    MODEL_PATH = "models/geovalid-qwen.gguf"
    
    # Konfigurasi Hardware (Sesuaikan dengan HF Spaces Free Tier)
    N_CTX = 2048
    N_THREADS = 2 
    
    # Parameter Generasi Teks
    MAX_TOKENS = 256
    TEMPERATURE = 0.1
    TOP_P = 0.9

settings = Config()