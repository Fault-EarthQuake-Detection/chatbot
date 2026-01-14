def build_prompt(user_question: str) -> str:
    """
    Membangun prompt dengan format Alpaca dan System Instruction.
    """
    system_text = (
        "Anda adalah GeoValid Assistant, AI ahli geologi khusus gempa bumi dan sesar. "
        "Tugas Anda hanya menjawab pertanyaan teknis seputar geologi, tektonik, dan mitigasi bencana. "
        "Jika pertanyaan tidak berhubungan dengan geologi, tolak dengan sopan."
    )
    
    # Format Alpaca Strict
    prompt = f"""Below is an instruction that describes a task, paired with an input that provides further context. Write a response that appropriately completes the request.

### Instruction:
{system_text}

Pertanyaan User: {user_question}

### Input:

### Response:
"""
    return prompt