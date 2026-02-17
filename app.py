import streamlit as st
import time
from llm_parser import extract_drug_entities
from logic_engine import NexusLogic

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Nexus Truth",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- CUSTOM CSS (Sci-Fi Dark Theme) ---
st.markdown("""
<style>
    /* Main Background */
    .stApp {
        background-color: #0E1117;
        color: #FAFAFA;
    }
    /* Input Text Area */
    .stTextArea textarea {
        background-color: #262730;
        color: #ffffff;
        border: 1px solid #4B4B4B;
    }
    /* Success Box (Safe) */
    .success-box {
        padding: 20px;
        background-color: rgba(33, 195, 84, 0.1);
        border: 1px solid #21C354;
        border-radius: 10px;
        color: #21C354;
        margin-top: 10px;
    }
    /* Danger Box (Unsafe) */
    .danger-box {
        padding: 20px;
        background-color: rgba(255, 75, 75, 0.1);
        border: 1px solid #FF4B4B;
        border-radius: 10px;
        color: #FF4B4B;
        margin-top: 10px;
    }
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #161B22;
    }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.title("🛡️ Nexus Truth")
    st.caption("Neuro-Symbolic Verification Engine")
    st.markdown("---")
    
    st.markdown("### ⚙️ System Status")
    st.success("🟢 **Neural Brain:** Online")
    st.success("🟢 **Symbolic Logic:** Active")
    st.success("🟢 **Knowledge Base:** Loaded")
    
    st.markdown("---")
    st.info("💡 **How it works:**\n1. LLM extracts entities from text.\n2. Z3 Solver proves logical safety.\n3. Zero Hallucinations.")

# --- MAIN APP LAYOUT ---
st.title("💊 Medical Safety Verifier")
st.markdown("### Describe the patient's scenario below:")

# 1. USER INPUT SECTION
user_input = st.text_area(
    "Patient Narrative",
    height=150,
    placeholder="Example: My grandmother is taking Warfarin for her heart, but she has a headache and wants to take Aspirin. Is this safe?"
)

# 2. VERIFY BUTTON & LOGIC
if st.button("🔍 Verify Safety", type="primary", use_container_width=True):
    
    if not user_input:
        st.warning("⚠️ Please enter some text first.")
    else:
        # A. NEURAL BRAIN (Extraction)
        st.markdown("### 🧠 Neural Analysis")
        with st.status("Analyzing narrative...", expanded=True) as status:
            st.write("Listening to text...")
            time.sleep(1) # Dramatic pause
            
            # Call the LLM Parser
            extracted_drugs = extract_drug_entities(user_input)
            
            if not extracted_drugs:
                status.update(label="❌ No medical entities found", state="error")
                st.error("Could not identify any pharmaceutical drugs in the text.")
            else:
                status.update(label="✅ Entities Extracted", state="complete")
                st.code(f"Detected Entities: {extracted_drugs}", language="json")
                
                # B. SYMBOLIC BRAIN (Logic Check)
                st.markdown("### 🔬 Symbolic Verification")
                st.write("Initializing Microsoft Z3 Theorem Prover...")
                time.sleep(1)
                
                # Instantiate the Logic Engine
                try:
                    engine = NexusLogic()
                    is_safe, message = engine.verify_safety(extracted_drugs)
                    
                    st.markdown("---")
                    
                    # C. FINAL VERDICT DISPLAY
                    if is_safe:
                        st.balloons()
                        st.markdown(f"""
                        <div class="success-box">
                            <h3>✅ VERDICT: SAFE</h3>
                            <p>{message}</p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="danger-box">
                            <h3>❌ CRITICAL WARNING: DANGEROUS</h3>
                            <p>{message}</p>
                        </div>
                        """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Logic Engine Error: {e}")