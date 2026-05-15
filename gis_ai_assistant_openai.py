import json
import os

# ملاحظة: ستحتاج لتنصيب مكتبة openai عبر: pip install openai
try:
    from openai import OpenAI
except ImportError:
    pass

def mock_ai_logic(user_input):
    """دالة احتياطية في حال عدم وجود رصيد"""
    user_input = user_input.lower()
    result = {"location": "غير معروف", "crop": "عام", "analysis_type": "classification", "compare": False}
    if "منوفية" in user_input: result["location"] = "المنوفية"
    if "منيا" in user_input: result["location"] = "المنيا"
    if "قمح" in user_input: result["crop"] = "wheat"
    if "حالة" in user_input: result["analysis_type"] = "health"
    if "سابق" in user_input or "فاتت" in user_input: result["compare"] = True
    return result

def get_openai_response(user_input, api_key):
    client = OpenAI(api_key=api_key)
    tools = [{
        "type": "function",
        "function": {
            "name": "analyze_gis",
            "parameters": {
                "type": "object",
                "properties": {
                    "location": {"type": "string"},
                    "crop": {"type": "string"},
                    "analysis_type": {"type": "string", "enum": ["classification", "health", "risk"]},
                    "compare": {"type": "boolean"}
                },
                "required": ["location", "analysis_type"]
            }
        }
    }]
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": user_input}],
        tools=tools,
        tool_choice="required"
    )
    return json.loads(response.choices[0].message.tool_calls[0].function.arguments)

if __name__ == "__main__":
    print("--- GIS AI Assistant (OpenAI Mode) ---")
    api_key = input("Enter OpenAI API Key (أو اضغط Enter لاستخدام الـ Mock): ")
    user_q = input("\nماذا تريد أن تعرف؟\n> ")
    
    if api_key:
        try:
            res = get_openai_response(user_q, api_key)
        except:
            print("خطأ في الـ API، سيتم استخدام الـ Mock...")
            res = mock_ai_logic(user_q)
    else:
        res = mock_ai_logic(user_q)
        
    print(json.dumps(res, indent=4, ensure_ascii=False))
