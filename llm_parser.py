import google.generativeai as genai
import json
import re

# --- CONFIGURATION ---
# ⚠️ PASTE YOUR API KEY HERE ⚠️
API_KEY = "PASTE_YOUR_API_KEY_HERE"

# Try to configure, but don't crash if it fails
try:
    genai.configure(api_key=API_KEY)
except:
    pass

def extract_drug_entities(user_text):
    print(f"\n🎧 Neural Brain listening to: '{user_text}'")

    # 1. TRY THE AI (REAL MODE)
    try:
        # We try the standard pro model which often has better availability
        model = genai.GenerativeModel('gemini-pro')
        
        prompt = f"""
        Extract pharmaceutical drug names from this text: "{user_text}"
        Return ONLY a JSON list of strings. Example: ["DrugA", "DrugB"]
        """
        
        response = model.generate_content(prompt)
        text = response.text
        
        # Cleanup
        clean_text = re.sub(r"```json|```", "", text).strip()
        drug_list = json.loads(clean_text)
        
        print(f"   ✅ Entities Extracted (via AI): {drug_list}")
        return drug_list

    except Exception as e:
        # 2. FALLBACK (DEMO MODE)
        # If the API fails (429 or 404), we use keyword matching to keep the app running.
        print(f"   ⚠️ API Error ({e}). Switching to Backup System...")
        
        found_drugs = []
        # Our mini-database of known drugs for the demo
        known_drugs = ["Warfarin", "Aspirin", "Ibuprofen", "Paracetamol", "Metformin", "Amoxicillin"]
        
        for drug in known_drugs:
            if drug.lower() in user_text.lower():
                found_drugs.append(drug)
        
        print(f"   ✅ Entities Extracted (via Backup): {found_drugs}")
        return found_drugs

# --- TEST AREA ---
if __name__ == "__main__":
    # Test 1
    extract_drug_entities("I am taking Warfarin and Aspirin.")
    
    # Test 2
    extract_drug_entities("My doctor gave me Metformin for diabetes.")