from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.services.guardrails import check_special_cases
from app.services.prompt import build_prompt
from app.services.llm_engine import LLMEngine

router = APIRouter()

@router.post("/chatbot-fine-tunning", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    user_q = request.question.strip()
    
    # 1. Cek Guardrails (Satpam)
    manual_response = check_special_cases(user_q)
    if manual_response:
        return ChatResponse(answer=manual_response)

    try:
        # 2. Build Prompt
        final_prompt = build_prompt(user_q)
        
        # 3. Generate via LLM Engine
        ai_response = LLMEngine.generate_answer(final_prompt)
        
        return ChatResponse(answer=ai_response)
        
    except Exception as e:
        print(f"Error: {str(e)}")
        raise HTTPException(status_code=500, detail="Terjadi kesalahan pada server AI.")