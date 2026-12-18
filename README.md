# Smart Virtual Hospital Receptionist (Triage Kiosk)

A **hybrid rule-based + LLM emergency department triage kiosk** designed around the **PPUM (Pusat Perubatan Universiti Malaya) triage guideline**. Built as a Final Year Project (FYP) in Computer Science (Artificial Intelligence) at Universiti Malaya, the system assigns primary triage urgency colours for adults (ages 18–64, non-pregnant) to support fast check-in—with a nurse confirming every result.

| Colour | PPUM Level | Meaning |
| :--- | :--- | :--- |
| 🔴 **Red** | T1 | Immediate |
| 🟡 **Yellow** | T2 | Within 30 min |
| 🟢 **Green** | T3 | Within 90 min |
| 🔵 **Blue** | T4 | Within 180 min (may be advised outpatient clinic/GP) |
| ⚪ **Triage Counter** | — | Kiosk cannot decide; escalated for nurse assessment |

> **Status:** `v1` Frozen & Evaluated (`git tag v-final-eval`). *Research prototype using fictional and published cases only.*

---

## ⚙️ Architecture: Rules First, LLM Second

Instead of letting an LLM make unguarded clinical decisions, the kiosk uses a **deterministic decision tree** backed by an **LLM safety net that can only raise urgency, never lower it**:

1. **Start Screen (Danger Signs + Age/Pregnancy Check):** Immediate danger signs → 🔴 **Red** at once.
2. **Fixed Tap-Only Question Tree (≤5 questions, 244 full paths):**
   - 1st "Not sure" (non-danger) → LLM writes 1 simpler Yes/No question.
   - 2nd "Not sure" or "Other" → ⚪ **Triage Counter**.
3. **Optional Free-Text Line (English or Malay):** Shown for Yellow / Green / Blue only.
4. **LLM Second Opinion (Groq `openai/gpt-oss-120b`, strict JSON schema):** Final Colour = **more urgent** of (Rules, LLM) — *raise only*.
5. **Output Validator (up to 3 attempts):** Blocks diagnosis, advice, or reassurance; fallback on failure → ⚪ **Triage Counter**.
6. **Result Slip + Staff Summary:** LLM writes a short note for the nurse.

### Example: LLM Safety Net in Action
* **Case (Semigran S01):** Taps indicate mild stomach pain with no danger signs → **Rules: Green**.
* **Patient typed:** *"I have been confused and drowsy for several hours."*
* **LLM Second Opinion:** Flags confusion as a danger sign → **LLM: Red**.
* **Final Result:** **Red** (correctly escalated).

---

## 📊 Evaluation & Results (Ablation Study)

The frozen system (`v-final-eval`) was evaluated across **69 final test cases × 2 versions (`Rules only` vs. `Rules + LLM`) × 3 runs = 414 records**, using an independent LLM (`openai/gpt-oss-20b`) as a simulated patient:

| Test Set | Cases | Under-triage (Rules / +LLM) | Any Step Down (Rules / +LLM) | Over-triage (Rules / +LLM) | Accuracy (Rules / +LLM) | Macro-F1 (Rules / +LLM) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Internal (PPUM Holdout)** | 30 | **0% / 0%** | 2.4% / **0%** | 10.6% / 14.1% | 82.2% / 81.1% | 0.80 / 0.79 |
| **Independent (Post-Freeze)** | 15 | **0% / 0%** | 7.7% / **2.6%** | 17.9% / 25.6% | 64.4% / 62.2% | 0.67 / 0.65 |
| **External (Semigran et al.)** | 24 | 19.0% / **14.3%** | 8.1% / **6.5%** | 37.1% / 40.3% | 47.2% / 45.8% | 0.49 / 0.46 |

### Key Takeaways
* **Zero under-triage** on all urgent internal and independent test cases; no urgent case in any set was assigned Blue.
* **Safety net verified:** The LLM second opinion reduced step-down errors on every test set (cutting Internal to 0%), with **0 LLM failures** and **0 unsafe replies** passing the output validator.
* **Tree integrity verified:** An automated script walked all **244 paths** (`Red: 81, Yellow: 105, Green: 40, Blue: 5, Counter: 13`) confirming 0 dead ends, 0 loops, ≤5 questions per path, and danger signs always routed to Red.

---

## 🛠️ Tech Stack
* **Language:** Python
* **UI:** Streamlit
* **LLM & Inference:** Groq API (`openai/gpt-oss-120b` for kiosk, `openai/gpt-oss-20b` for simulated patient) with strict JSON-schema output
* **Testing:** `pytest` (119 automated tests)

---

## 📂 Project Structure

```text
smart-triage-receptionist/
├── app.py                              # Streamlit kiosk UI
├── engine/
│   ├── tree_data.py                    # Question tree & path-end categories
│   ├── question_tree.py                # Tree logic & automated 244-path validator
│   └── start_check.py                  # Start-screen danger signs check
├── llm/
│   ├── prompts.py                      # Second opinion, clarifying & summary prompts
│   └── validator.py                    # Output safety & schema validator
└── evaluation/
    ├── cases/                          # Test sets (ppum_cases, unseen_cases, semigran_adult)
    ├── figures/evaluation_flow.png     # Evaluation flow diagram
    ├── results/final/summary.md        # Full metrics & confusion matrices
    ├── METHOD.md                       # Evaluation methodology
    └── TUNING_LOG.md                   # Tuning rounds & before/after scores

```
---


## 🚀 How to Run

    # Run the kiosk (Rules + LLM)
    .venv/bin/python -m streamlit run app.py

    # Run baseline mode (Rules only)
    USE_LLM=0 .venv/bin/python -m streamlit run app.py

    # Run the automated test suite (119 tests)
    .venv/bin/python -m pytest

---

## ⚠️ Limitations & Next Steps
- **Limitations:** Tested on simulated patients and AI-drafted labels from an OCR copy of the PPUM guideline; small sample sizes mean results demonstrate feasibility rather than clinical certification.
- **Upcoming:** Clinician review with PPUM staff, plus a potential post-freeze `v2` adding medical-history tick boxes (travel, surgery, comorbidities), duration questions for moderate pain, and `temperature=0` tuning.

---

## 👤 Author
**Phang Yee En**  
B.CompSc (Artificial Intelligence), Universiti Malaya  
GitHub: [@YeeEn2004](https://github.com/YeeEn2004)
