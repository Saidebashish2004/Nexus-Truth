import google.generativeai as genai

# ⚠️ PASTE YOUR API KEY HERE ⚠️
API_KEY = "PASTE_YOUR_API_KEY_HERE"

try:
    genai.configure(api_key=API_KEY)
    print("🔍 Checking available models for your API key...\n")
    
    available_models = []
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"   ✅ Found: {m.name}")
            available_models.append(m.name)
            
    if not available_models:
        print("\n❌ No models found. Your API key might be invalid or has no access.")
    else:
        print(f"\n🎉 Success! You have access to {len(available_models)} models.")

except Exception as e:
    print(f"\n❌ CRITICAL ERROR: {e}")