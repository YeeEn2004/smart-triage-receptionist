# Smart Virtual Hospital Receptionist
### An AI-Assisted Triage Kiosk Using LLMs and Rule-Based Decision Making

## Overview

The **Smart Virtual Hospital Receptionist** is an AI-assisted hospital check-in kiosk designed to support the initial triage process in emergency departments.

The system combines a structured rule-based decision engine with a Large Language Model (LLM) to assess patient-reported symptoms and assign a preliminary triage category based on PPUM (University Malaya Medical Centre) triage guidelines.

It uses a hybrid approach: rule-based logic handles structured symptom assessment and safety checks, while the LLM helps interpret additional patient information and identify potentially overlooked warning signs.

The system is designed as a research prototype, with all triage results requiring confirmation by a healthcare professional.

## Key Features

- **Interactive Symptom Assessment:** Guides patients through a structured, tap-based questionnaire.
- **Rule-Based Triage Engine:** Applies predefined triage rules to classify patient urgency.
- **LLM Integration:** Uses an LLM to interpret additional symptom descriptions and provide a second opinion.
- **Dynamic Clarification:** Generates simpler follow-up questions when patients are unsure about their answers.
- **Safety-Oriented Decision Making:** The LLM can increase urgency but cannot downgrade the rule-based triage result.
- **Automated Output Validation:** Validates LLM responses to ensure they follow the expected format and constraints.
- **Staff Summary Generation:** Produces a short summary of patient responses for healthcare staff.

## System Architecture

The system follows a hybrid AI architecture that combines deterministic rule-based logic with LLM-based language understanding.

1. **Initial Safety Screening:** Checks for critical danger signs. Patients with emergency symptoms are immediately assigned Red triage.
2. **Structured Symptom Assessment:** Uses a predefined decision tree to collect symptom information through interactive questions.
3. **LLM-Based Clarification:** Generates a simpler Yes/No question when a patient is unsure about a non-danger question.
4. **Rule-Based Classification:** Determines the initial triage category based on the patient's responses.
5. **LLM Second Opinion:** Analyses the collected answers and optional additional symptom descriptions to identify potential warning signs.
6. **Final Decision:** Selects the more urgent result between the rule-based engine and the LLM.
7. **Output Validation:** Checks LLM responses for valid categories, concise explanations and compliance with output constraints.
8. **Result Generation:** Displays the preliminary triage result and generates a summary for healthcare staff.

### Triage Categories

| Category | PPUM Level | Target Response Time |
|---|---|---|
| Red | T1 | Immediate |
| Yellow | T2 | Within 30 minutes |
| Green | T3 | Within 90 minutes |
| Blue | T4 | Within 180 minutes |
| Triage Counter | — | Requires nurse assessment |

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application logic and triage decision engine |
| Streamlit | Interactive kiosk interface |
| Groq API | LLM API integration |
| OpenAI GPT-OSS-120B | Symptom interpretation and second opinion |
| JSON Schema | Structured LLM output validation |
| Pytest | Automated testing |

## Evaluation

An ablation study was conducted to compare two system configurations:

- **Rules Only:** Uses the rule-based decision engine without LLM integration.
- **Rules + LLM:** Combines rule-based classification with LLM-based clarification and a second opinion.

The evaluation used 69 test cases from three datasets:

- Internal Test Set: 30 PPUM-derived cases.
- Independent Test Set: 15 unseen cases.
- External Test Set: 24 published Semigran symptom-checker vignettes.

Each configuration was evaluated across three runs, resulting in **414 evaluation records**.

### Evaluation Results

| Dataset | Configuration | Accuracy | Macro-F1 | Under-Triage |
|---|---|---:|---:|---:|
| Internal | Rules Only | 82.2% | 0.80 | 0% |
| Internal | Rules + LLM | 81.1% | 0.79 | 0% |
| Independent | Rules Only | 64.4% | 0.67 | 0% |
| Independent | Rules + LLM | 62.2% | 0.65 | 0% |
| External | Rules Only | 47.2% | 0.49 | 19.0% |
| External | Rules + LLM | 45.8% | 0.46 | 14.3% |

### Key Findings

- The LLM reduced step-down classification errors across all three datasets.
- The LLM improved the handling of urgent symptoms by raising triage urgency when additional warning signs were identified.
- No urgent internal or independent test case was classified as Green or Blue.
- The LLM introduced some additional over-triage, while overall accuracy did not improve.
- The external dataset highlighted challenges in generalising across different triage guidelines.

## Testing and Validation

The structured question tree contains **244 possible paths**.

An automated validation script was developed to check:

- No dead ends or broken question links.
- No infinite loops.
- Maximum of five questions per assessment path.
- Critical danger responses always lead to Red triage.
- Normal classification paths include a pain or severity assessment.

The automated path validation identified zero structural issues.

The project also includes 119 automated tests using Pytest.

## Limitations

- The system is a research prototype and is not intended for independent clinical use.
- Evaluation was conducted using fictional and published cases rather than real patient interactions.
- PPUM-derived labels have not yet been clinically validated.
- The LLM may produce inconsistent outputs due to the probabilistic nature of language models.
- The external dataset uses a different triage standard, which affects direct comparison.

## Project Scope

- Adult patients aged 18–64.
- Excludes pregnant patients and other cases outside the defined scope.
- All uncertain or unsupported cases are directed to a nurse for further assessment.
- All triage results require healthcare professional confirmation.

## Future Improvements

- Conduct clinician reviews to validate triage rules and derived labels.
- Expand the symptom questionnaire to cover additional medical conditions and risk factors.
- Improve classification for less urgent cases.
- Evaluate the system using a larger and more diverse dataset.
- Explore conversational AI approaches for more flexible symptom collection.

## What I Learned

Through this project, I gained practical experience in:

- Integrating LLM APIs into Python applications.
- Designing prompts for structured information extraction.
- Combining LLM-based language understanding with deterministic rule-based systems.
- Implementing JSON-based output validation and safety constraints.
- Developing interactive AI applications using Streamlit.
- Designing ablation studies and evaluating AI system performance.
- Analysing model errors, limitations and generalisation challenges.

## Project Status

**Version 1:** Development and evaluation completed. Further improvements will be considered after clinician feedback.

*Academic Final Year Project | Universiti Malaya | 2026–2027*

**Disclaimer:** This project is an academic research prototype, not a medical diagnostic tool. It does not replace professional medical assessment or clinical decision-making.
