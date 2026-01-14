import os
from llama_cpp import Llama
from app.config import settings

class LLMEngine:
    _model = None

    @classmethod
    def get_model(cls):
        """Memastikan model hanya di-load sekali (Singleton Pattern)"""
        if cls._model is None:
            print(f"⏳ Loading Model dari {settings.MODEL_PATH}...")
            
            if not os.path.exists(settings.MODEL_PATH):
                raise RuntimeError(f"❌ Model tidak ditemukan di {settings.MODEL_PATH}")
                
            cls._model = Llama(
                model_path=settings.MODEL_PATH,
                n_ctx=settings.N_CTX,
                n_threads=settings.N_THREADS,
                verbose=False
            )
            print("✅ Model GeoValid Siap Digunakan!")
            
        return cls._model
    
    @classmethod
    def generate_answer(cls, prompt: str) -> str:
        llm = cls.get_model()
        
        output = llm(
            prompt,
            max_tokens=500,
            
            # --- UBAH BAGIAN INI (OBAT LOOPING) ---
            temperature=0.2,       # Naikkan dikit biar gak terlalu kaku (0.1 -> 0.2)
            top_p=0.95,            # Variasi dikit
            repeat_penalty=1.3,    # <--- INI KUNCINYA! (Naikkan ke 1.3 biar dia MUAL kalau ngulang kata)
            top_k=40,              # Tambahan kestabilan
            
            # Tambahkan Stop Words lebih banyak biar dia dipaksa berhenti
            stop=[
                "### Instruction:", 
                "### Input:", 
                "Below is", 
                "### End", 
                "\n\n\n"
            ],
            echo=False
        )
        return output['choices'][0]['text'].strip()