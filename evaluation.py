import nltk
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from app.rag import answer_question, embeddings


test_data = [
    {
        "question": "Apa itu sesar lembang?",
        "reference": "Sesar Lembang adalah patahan geser aktif yang terletak di Kecamatan Lembang, Kabupaten Bandung Barat, Jawa Barat."
    },
    {
        "question": "Bagaimana mekanisme sesar mendatar?",
        "reference": "Sesar mendatar atau strike-slip fault terjadi ketika dua blok batuan bergeser secara horizontal satu sama lain."
    },
    {
        "question": "Apa dampak gempa akibat sesar aktif?",
        "reference": "Gempa akibat sesar aktif dapat menyebabkan kerusakan bangunan, tanah longsor, dan retakan pada permukaan tanah."
    }
]

def calculate_evaluation():
    print("\n📊 --- MEMULAI EVALUASI MODEL (SEMANTIC SIMILARITY ONLY) ---")
    print(f"Jumlah Pertanyaan Uji: {len(test_data)}")
    print("-" * 75)
    # Header tabel disesuaikan (Hapus kolom BLEU)
    print(f"{'PERTANYAAN':<35} | {'SEMANTIC':<10} | {'STATUS'}")
    print("-" * 75)

    total_semantic = 0

    for item in test_data:
        q = item['question']
        ref_text = item['reference']
        
        # 1. Generate Jawaban Bot
        try:
            cand_text = answer_question(q)
        except Exception as e:
            print(f"Error pada pertanyaan '{q}': {e}")
            cand_text = ""

       
        # --- SEMANTIC SIMILARITY (Fokus Utama) ---
        # Kita pakai model embedding yang sama dengan RAG untuk vektorisasi
        vec_ref = embeddings.embed_query(ref_text)
        vec_cand = embeddings.embed_query(cand_text)
        
        # Hitung jarak cosinus (0.0 - 1.0)
        semantic_score = cosine_similarity([vec_ref], [vec_cand])[0][0]

        # Akumulasi
        total_semantic += semantic_score
        
        # Status
        status = "Bagus" if semantic_score > 0.7 else "Kurang"
        
        # Print per baris
        print(f"{q[:32]+'...':<35} | {semantic_score:.4f}     | {status}")

    # Rata-rata
    avg_semantic = total_semantic / len(test_data)
    
    print("-" * 75)
    print(f"RATA-RATA SEMANTIC SCORE : {avg_semantic:.4f} (Kecocokan Makna)")
    print("-" * 75)
    
    if avg_semantic > 0.75:
        print("Kesimpulan: Model SANGAT AKURAT secara makna.")
    elif avg_semantic > 0.6:
        print("Kesimpulan: Model CUKUP RELEVAN, makna tersampaikan.")
    else:
        print("Kesimpulan: Model perlu perbaikan konteks.")

if __name__ == "__main__":
    calculate_evaluation()



# import nltk
# import numpy as np
# from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
# from sklearn.metrics.pairwise import cosine_similarity
# from app.rag import answer_question, embeddings # Import embedding dari rag.py

# # Download tokenizer jika belum ada
# # Download tokenizer data (WAJIB DUA-DUANYA)
# try:
#     nltk.data.find('tokenizers/punkt')
#     nltk.data.find('tokenizers/punkt_tab') # <--- Tambahan Wajib
# except LookupError:
#     nltk.download('punkt')
#     nltk.download('punkt_tab') # <--- Tambahan Wajib

# # --- DATASET UJIAN ---
# test_data = [
#     {
#         "question": "Apa itu sesar lembang?",
#         "reference": "Sesar Lembang adalah patahan geser aktif yang terletak di Kecamatan Lembang, Kabupaten Bandung Barat, Jawa Barat."
#     },
#     {
#         "question": "Bagaimana mekanisme sesar mendatar?",
#         "reference": "Sesar mendatar atau strike-slip fault terjadi ketika dua blok batuan bergeser secara horizontal satu sama lain."
#     },
#     {
#         "question": "Apa dampak gempa akibat sesar aktif?",
#         "reference": "Gempa akibat sesar aktif dapat menyebabkan kerusakan bangunan, tanah longsor, dan retakan pada permukaan tanah."
#     }
# ]

# def calculate_evaluation():
#     print("\n📊 --- MEMULAI EVALUASI MODEL (BLEU + SEMANTIC) ---")
#     print(f"Jumlah Pertanyaan Uji: {len(test_data)}")
#     print("-" * 95)
#     print(f"{'PERTANYAAN':<30} | {'BLEU':<8} | {'SEMANTIC':<8} | {'STATUS'}")
#     print("-" * 95)

#     total_bleu = 0
#     total_semantic = 0
#     chencherry = SmoothingFunction()

#     for item in test_data:
#         q = item['question']
#         ref_text = item['reference']
        
#         # 1. Generate Jawaban Bot
#         try:
#             cand_text = answer_question(q)
#         except Exception as e:
#             print(f"Error pada pertanyaan '{q}': {e}")
#             cand_text = ""

#         # --- METRIK 1: BLEU SCORE (Kecocokan Kata) ---
#         ref_tokens = nltk.word_tokenize(ref_text.lower())
#         cand_tokens = nltk.word_tokenize(cand_text.lower())
        
#         bleu = sentence_bleu(
#             [ref_tokens], 
#             cand_tokens, 
#             weights=(0.5, 0.5), 
#             smoothing_function=chencherry.method1
#         )

#         # --- METRIK 2: SEMANTIC SIMILARITY (Kecocokan Makna) ---
#         # Kita pakai model embedding yang sama dengan RAG untuk vektorisasi
#         vec_ref = embeddings.embed_query(ref_text)
#         vec_cand = embeddings.embed_query(cand_text)
        
#         # Hitung jarak cosinus (0.0 - 1.0)
#         semantic_score = cosine_similarity([vec_ref], [vec_cand])[0][0]

#         # Akumulasi
#         total_bleu += bleu
#         total_semantic += semantic_score
        
#         # Status (Kita anggap bagus jika Semantic > 0.7 karena makna lebih penting)
#         status = "✅ Bagus" if semantic_score > 0.7 else "⚠️ Kurang"
        
#         # Print per baris
#         print(f"{q[:27]+'...':<30} | {bleu:.4f}   | {semantic_score:.4f}   | {status}")

#     # Rata-rata
#     avg_bleu = total_bleu / len(test_data)
#     avg_semantic = total_semantic / len(test_data)
    
#     print("-" * 95)
#     print(f"RATA-RATA BLEU SCORE     : {avg_bleu:.4f} (Kecocokan Kata)")
#     print(f"RATA-RATA SEMANTIC SCORE : {avg_semantic:.4f} (Kecocokan Makna)")
#     print("-" * 95)
    
#     if avg_semantic > 0.75:
#         print("🏅 Kesimpulan: Model SANGAT AKURAT secara makna.")
#     elif avg_semantic > 0.6:
#         print("🥈 Kesimpulan: Model CUKUP RELEVAN, makna tersampaikan.")
#     else:
#         print("🥉 Kesimpulan: Model perlu perbaikan konteks.")

# if __name__ == "__main__":
#     calculate_evaluation()