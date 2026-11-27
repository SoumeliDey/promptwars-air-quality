# Urban Air Quality Assistant

A Streamlit web application for **Challenge 6** of **PromptWars**, helping households navigate poor urban air quality, winter smog, and construction dust with practical low-emission routines, indoor air quality hacks, sustainable alternatives, and **Direct Impact** guidance.

## Live Demo
- **Deployed App:** https://nupzumq5ba8zazepb4l2vk.streamlit.app/
- **Repository:** https://github.com/SoumeliDey/promptwars-air-quality

## Key Features
- **Scenario Presets & Custom Inputs:** Switch between presets or customize location, air quality conditions, household profile, daily routine, and specific constraints.
- **Structured Recommendations:** Organizes guidance under **Low-Emission Daily Routines**, **Indoor Air Quality Hacks**, and **Sustainable Alternatives**, each paired with a **Direct Impact** explanation.
- **Resilient AI + Fallback Mode:** Uses the Google Gen AI SDK (`google-genai`) when live mode and an API key are configured, falling back cleanly to a structured local plan if live requests encounter demand spikes or errors.
- **Caching & State Management:** Uses `@st.cache_data` and Streamlit session state callbacks for responsive scenario switching, form resets, and input validation.

## Run Locally
1. Clone the repository and install dependencies (`streamlit`, `google-genai`, and test tools).
2. Optionally set `USE_LIVE_GEMINI=1` and `GEMINI_API_KEY` in your environment for live Gemini generation.
3. Start the app:
   ```bash
   streamlit run app.py

## Project Structure

- `app.py` — Streamlit UI entry point handling scenario preset selection, session state callbacks, input validation, caching (`@st.cache_data`), and plan rendering.
- `ai_advisor.py` — Sanitizes profile inputs, formats model prompts, calls `google-genai` when live mode and an API key are configured, and falls back cleanly to a structured local plan on errors or demand spikes.
- `presets.py` — Defines built-in sample air quality and urban smog scenarios (`SCENARIO_PRESETS`).
- `tests/` — Automated unit and edge-case test suite covering input handling and plan generation.
- `README.md` — Project overview, live links, key features, and local setup instructions.
