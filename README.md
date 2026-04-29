# Mom's Verdict: Safety-Aware Multilingual Review Synthesizer

**🎬 [Watch the 3-Minute Code Walkthrough on Loom](https://www.loom.com/share/2d0af7d059164cad8ea1fe45e6de002c)**

## 1. The Problem (And The Novel Twist)
While standard e-commerce platforms synthesize reviews into simple "Pros and Cons", products for babies and mothers require a higher standard of care: **Safety**.

This project ingests raw, messy, bilingual (English & Arabic) product reviews and outputs a structured **Mom's Verdict**.

**The Novel Twist:** The AI actively scans for safety anomalies (e.g., "wheel locked up", "rash"). If it detects a hazard, it isolates the quotes, classifies the severity, and sets a boolean `escalate_to_qa` flag.

Furthermore, it aggressively handles **uncertainty**. If the reviews are generic ("good", "ممتاز") or off-topic, it refuses to hallucinate pros/cons and gracefully degrades by setting `is_sufficient_data` to false.

## 2. Setup (Runs in < 2 minutes)
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Set your API Key securely:**
   Create a `.env` file in the root directory (or use the created one) and add your Google Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
   *You can get a free key from [Google AI Studio](https://aistudio.google.com/).*

3. **Run the Evaluations:**
   ```bash
   python -m evaluations.run_evals
   ```

## 3. Architecture & Tradeoffs
*   **Pydantic + Gemini Structured Outputs:** Instead of using heavy orchestration frameworks like LangChain, I opted for direct API calls using the modern `google-genai` SDK. This guarantees perfect JSON structures enforced by Pydantic schemas natively, reducing overhead and unpredictable abstractions.
*   **Model Choice (gemini-flash-latest):** Selected for its speed, generous free tier, and exceptional bilingual (English/Arabic) reasoning capabilities. Using the latest rolling alias ensures the code remains stable against model deprecations.
*   **Uncertainty Handling:** Evaluated explicitly via `is_sufficient_data`. A naive summarizer will invent pros like "Good quality" for a review that just says "Nice". This system is prompted to explicitly return null and fail safely when grounding isn't possible.
*   **Robust Exception Handling:** If the API fails or rate limits, the system safely falls back to a Pydantic-compliant error state rather than crashing the application pipeline.

## 4. Tooling Transparency
*   **AI Assistants Used:** Gemini 3.1 Pro was utilized as a pair-programming partner.
*   **Workflow:** Used for rapid iteration on Pydantic schema validation, translating nuanced test cases into culturally accurate Arabic, and migrating the codebase from deprecated SDKs to the modern `google-genai` standard.

## 5. Evals
The project includes a suite of 5 test cases covering:
1. Rich, mixed-language reviews.
2. Severe safety hazards (Tests the `escalate_to_qa` trigger).
3. Generic uncertainty (Tests the refusal check).
4. Off-topic inputs (Tests the refusal check).
5. Mixed sentiment with minor defects (Tests hazard detection threshold).

The evaluation script `run_evals.py` automatically grades the model's outputs against expected safety flags and sufficiency booleans. **Note:** A 4-second rate limiter is built into the eval loop to accommodate free-tier API constraints.

## 6. What I would build next
*   **Dynamic Context Injection:** Allowing the user to input a "Mom Profile" (e.g., "I live in a small apartment") to tailor the verdict specifically to their constraints.
*   **Vector DB RAG:** Instead of passing all reviews at once, embed thousands of reviews and pull the top K most relevant semantic clusters before synthesizing.

## 7. Time Log
* **Problem Discovery & Scoping:** 1 hour
* **Prompt Engineering & Schema Design:** 1.5 hours
* **Pipeline Build & API Migration (to google-genai):** 1.5 hours
* **Evals Setup & Rate Limiting:** 1 hour
* **Total Time:** ~5 hours