import streamlit as st
from ai_advisor import generate_air_quality_plan
from presets import SCENARIO_PRESETS

st.set_page_config(page_title="Urban Air Quality Assistant", layout="centered")
st.title("Urban Air Quality Assistant")
st.caption("Practical low-emission routines, indoor air hacks, and impact guidance for winter smog")

preset_name = st.selectbox("Choose a sample scenario", list(SCENARIO_PRESETS.keys()))
preset = SCENARIO_PRESETS[preset_name]

location = st.text_input("Location / Neighborhood", value=preset["location"])
conditions = st.text_input("Smog / Air Quality Conditions", value=preset["conditions"])
household = st.text_input("Household & Vulnerability Profile", value=preset["household"])
routine = st.text_area("Daily Routine", value=preset["routine"])
focus = st.text_input("Specific Question or Constraint", value=preset["focus"])

if st.button("Generate Air Quality Plan", type="primary"):
    if not location.strip() or not routine.strip():
        st.warning("Please enter at least a location and daily routine.")
    else:
        with st.spinner("Tailoring recommendations and impact estimates..."):
            try:
                output = generate_air_quality_plan(
                    {
                        "location": location,
                        "conditions": conditions,
                        "household": household,
                        "routine": routine,
                        "focus": focus,
                    }
                )
                st.markdown(output)
            except Exception as exc:
                st.error(f"Error generating plan: {exc}")