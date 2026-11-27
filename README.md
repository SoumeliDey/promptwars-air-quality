# Urban Air Quality & Winter Smog Assistant

An interactive Streamlit web application built with **Generative AI** for **Virtual: PromptWars** to help families and urban communities make practical, low-emission choices during poor air quality and winter smog events.

## What It Does
- **Scenario & Household Inputs:** Supports presets (such as urban morning smog or traffic and construction dust) as well as custom scenarios tailored to location, conditions, household makeup, daily routine, and focus areas.
- **Structured Action Plans:** Generates practical recommendations across:
  1. **Low-Emission Daily Routines**
  2. **Indoor Air Quality Hacks**
  3. **Sustainable Alternatives**
- **Direct Impact Notes:** Pairs recommendations with clear explanations of how they reduce personal exposure or lower emissions and indoor PM2.5.
- **Resilient Generation:** Uses the Gemini API when enabled and includes a fast fallback plan so users still receive a structured guide during temporary API demand spikes (`503`).

## Project Structure
- `app.py` — Streamlit user interface and workflow
- `ai_advisor.py` — Prompting, Gemini client logic, and fallback plan generator
- `presets.py` — Preset urban air quality scenarios
- `requirements.txt` — Python dependencies (`streamlit`, `google-genai`)
- `.gitignore` — Excludes local virtual environments, cache files, and secret files

## Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
