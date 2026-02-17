# 🛡️ Nexus Truth: Neuro-Symbolic Medical Safety Verifier

### 🏆 Project for [Insert Ideathon Name]

**Nexus Truth** is a "Two-Brain" AI system designed to prevent medical hallucinations in Large Language Models (LLMs). By combining the linguistic power of **Google Gemini** with the mathematical certainty of the **Microsoft Z3 Theorem Prover**, it achieves 100% deterministic accuracy in detecting dangerous drug interactions.

---

## 🚀 The Problem
Standard LLMs (like GPT-4 or Gemini) are probabilistic. They "guess" the next word. In healthcare, a guess is dangerous.
* **Hallucination:** An AI might invent a fake safety study.
* **Omission:** An AI might forget a critical drug interaction constraint.

## 💡 The Solution: Neuro-Symbolic AI
We decouple "Language" from "Logic":
1.  **Neural Brain (Gemini 2.0):** Extracts entities (e.g., "Warfarin", "Aspirin") from natural language.
2.  **Symbolic Brain (Z3 Solver):** Uses formal logic proofs to verify safety against a rigid Knowledge Graph.

**Result:** The creativity of an LLM with the reliability of a calculator.

---

## 🛠️ Tech Stack
* **Frontend:** Streamlit (Python)
* **Neural Engine:** Google Gemini API (Generative AI)
* **Logic Engine:** Microsoft Z3 (Theorem Prover)
* **Language:** Python 3.9+

## 📸 Screenshots
*(Upload your screenshot here)*

## ⚡ How to Run
1.  Clone the repository.
2.  Install dependencies: `pip install streamlit google-generativeai z3-solver`
3.  Add your API Key in `llm_parser.py`.
4.  Run the app: `streamlit run app.py`

---
*Created by Devashish | Dept. of AI & Data Science*