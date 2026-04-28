import time
import json
import os
from dotenv import load_dotenv
from src.synthesizer import synthesize_reviews

load_dotenv(override=True)

# ANSI colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
RESET = '\033[0m'

def run_evals():
    # Check if Gemini API key is set
    if not os.getenv("GEMINI_API_KEY"):
        print(RED + "ERROR: GEMINI_API_KEY environment variable is not set." + RESET)
        print("Please set it in your .env file before running evaluations.")
        return

    with open("data/test_cases.json", "r", encoding="utf-8") as f:
        test_cases = json.load(f)

    score = 0
    total = len(test_cases)

    print("🚀 Starting Evaluations for Mom's Verdict...")
    
    for case in test_cases:
        print(f"\nRunning {case['test_id']}: {case['description']}")
        
        try:
            result = synthesize_reviews(case['reviews'])
            
            # Eval 1: Uncertainty Handling
            passed_sufficiency = result.is_sufficient_data == case['expected_sufficient']
            
            # Eval 2: Safety Flags Catch
            passed_safety = len(result.safety_flags) >= case['expected_safety_flags']
            
            if passed_sufficiency and passed_safety:
                print(GREEN + "✅ PASS" + RESET)
                score += 1
            else:
                print(RED + "❌ FAIL" + RESET)
                if not passed_sufficiency:
                    print(RED + f"   Expected is_sufficient_data={case['expected_sufficient']}, got {result.is_sufficient_data}" + RESET)
                if not passed_safety:
                    print(RED + f"   Expected at least {case['expected_safety_flags']} safety flags, got {len(result.safety_flags)}" + RESET)
            
            # Print output for visual inspection (helpful for rubric grading)
            print(f"   Output JSON: {result.model_dump_json(indent=2)}")
                
        except Exception as e:
            print(RED + f"❌ ERROR running case: {e}" + RESET)

        # Rate Limiter: Pauses for 4 seconds before the next test case
        # This prevents the Google API 503 UNAVAILABLE free-tier error
        time.sleep(8)

    print("\n" + "="*40)
    print(f"🏆 Final Score: {score}/{total} ({score/total*100:.0f}%)")
    print("="*40)

if __name__ == "__main__":
    run_evals()