import json
import os

# ملاحظة: ستحتاج لتنصيب مكتبة ollama عبر: pip install ollama
try:
    import ollama
except ImportError:
    print("Error: ollama library not found.")

def get_ollama_response(user_input):
    system_prompt = """
    You are a GIS Intent Parser. Your ONLY job is to extract parameters from the user's request.
    Do NOT make up any data, results, or years. 
    Return ONLY a JSON object with these exact keys:
    - location: (string)
    - crop: (string or null)
    - analysis_type: (string: "health", "classification", or "risk")
    - compare: (boolean)

    Example Input: "How is the wheat in Minya compared to last year?"
    Example Output: {"location": "Minya", "crop": "wheat", "analysis_type": "health", "compare": true and years}
    """
    # Changed model to 'mistral' because it is already available on this system
    response = ollama.chat(model='mistral', messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': user_input},
    ])
    raw = response['message']['content']
    # Find the JSON part in case the model adds extra text
    start = raw.find('{')
    end = raw.rfind('}') + 1
    if start == -1 or end == 0:
        raise ValueError(f"Could not find JSON in response: {raw}")
    return json.loads(raw[start:end])

if __name__ == "__main__":
    print("--- GIS AI Assistant (Ollama Mode - Smart Local) ---")
    user_q = input("\nماذا تريد أن تعرف؟ (تأكد من تشغيل Ollama)\n> ")
    try:
        res = get_ollama_response(user_q)
        print(json.dumps(res, indent=4, ensure_ascii=False))
    except Exception as e:
        print(f"Error: {e}")
