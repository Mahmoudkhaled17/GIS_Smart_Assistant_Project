import json
from google import genai

# الإعدادات: مفتاح الـ API الخاص بك
GOOGLE_API_KEY = "AIzaSyC9VbP23hfLMtEr-5Oa3ycHHORC-Kk8QXk"

def get_gemini_response(user_input):
    # استخدام المكتبة الجديدة google-genai
    client = genai.Client(api_key=GOOGLE_API_KEY)
    
    system_prompt = """
    You are a GIS Intent Parser. Your ONLY job is to extract parameters from the user's request.
    Do NOT make up any data, results, or years. 
    Return ONLY a JSON object with these exact keys:
    - location: (string)
    - crop: (string or null)
    - analysis_type: (string: "health", "classification", or "risk")
    - compare: (boolean)

    Example Input: "How is the wheat in Minya compared to last year?"
    Example Output: {"location": "Minya", "crop": "wheat", "analysis_type": "health", "compare": true}
    """
    
    # استخدام الموديل المتوفر في حسابك حالياً (Gemini 2.0 Flash)
    # لقد دمجنا التعليمات في الـ prompt لضمان التوافق التام
    full_prompt = f"{system_prompt}\n\nUser Request: {user_input}"
    
    response = client.models.generate_content(
        model='gemini-2.0-flash',
        contents=full_prompt
    )
    
    raw = response.text
    
    # استخراج الـ JSON بدقة
    start = raw.find('{')
    end = raw.rfind('}') + 1
    if start == -1 or end == 0:
        raise ValueError(f"Could not find JSON in response: {raw}")
    
    return json.loads(raw[start:end])

if __name__ == "__main__":
    print("--- GIS AI Assistant (Google GenAI SDK - Gemini 2.0) ---")
    
    user_q = input("\nماذا تريد أن تعرف؟\n> ")
    try:
        res = get_gemini_response(user_q)
        print(json.dumps(res, indent=4, ensure_ascii=False))
    except Exception as e:
        # إذا انتهى الكوتا الخاص بـ 2.0، سنقترح تجربة موديل آخر
        print(f"Error: {e}")
        if "429" in str(e):
            print("\n💡 تلميح: يبدو أن الكوتا الخاص بـ Gemini 2.0 انتهى. يمكنك محاولة تغيير الموديل إلى 'gemini-1.5-flash' في الكود.")
