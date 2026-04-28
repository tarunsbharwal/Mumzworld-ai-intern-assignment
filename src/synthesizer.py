import os
from google import genai
from pydantic import ValidationError
from src.schemas import MomsVerdict
from dotenv import load_dotenv

load_dotenv(override=True)

# The new SDK handles client initialization more cleanly
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = """You are an expert AI product analyst for Mumzworld, the leading e-commerce platform for mothers in the Middle East[cite: 4].
Your task is to synthesize raw, messy, and multilingual customer reviews into a structured "Mom's Verdict".

CRITICAL INSTRUCTIONS:
1. UNCERTAINTY HANDLING: If the reviews are too sparse or irrelevant, you MUST set `is_sufficient_data` to False and return nulls[cite: 32, 64]. Do NOT invent facts[cite: 38].
2. SAFETY FIRST: Scan for hazards (choking, rashes). If severe, set `escalate_to_qa` to True[cite: 24].
3. BILINGUAL EXCELLENCE: The `verdict_ar` MUST read like native copy, not a translation[cite: 33, 41].
4. GROUNDING: Output must be grounded in the input[cite: 32].
"""

def synthesize_reviews(reviews_text: str, model_id: str = "gemini-flash-latest") -> MomsVerdict:
    """
    Uses the stable Gemini Flash alias for optimized multilingual synthesis and structured output validation.
    """
    try:
        response = client.models.generate_content(
            model=model_id,
            contents=f"Analyze these reviews: {reviews_text}",
            config={
                "system_instruction": SYSTEM_PROMPT,
                "response_mime_type": "application/json",
                "response_schema": MomsVerdict,
                "temperature": 0.0 # Deterministic for evaluation rigor
            }
        )
        return response.parsed

    except Exception as e:
        print(f"❌ Error during synthesis: {e}")
        # Pydantic strictly requires all fields to match their type definitions.
        # We provide safe fallback values matching the schema.
        return MomsVerdict(
            is_sufficient_data=False,
            overall_sentiment_score=0,
            verdict_en="Error processing request.",
            verdict_ar="خطأ في معالجة الطلب.",
            top_pros=[],
            top_cons=[],
            safety_flags=[], # Fixed: Must be an empty list, not a string
            escalate_to_qa=True
        )