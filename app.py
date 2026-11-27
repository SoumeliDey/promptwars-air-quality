import streamlit as st
from ai_advisor import generate_air_quality_plan
from presets import SCENARIO_PRESETS

st.set_page_config(page_title="Urban Air Quality Assistant", layout="centered")


@st.cache_data(show_spinner=False)
def get_preset_data(name: str) -> dict:
    return SCENARIO_PRESETS[name]


@st.cache_data(ttl=3600, show_spinner=False)
def get_cached_plan(
    location: str,
    conditions: str,
    household: str,
    routine: str,
    focus: str,
) -> str:
    return generate_air_quality_plan(
        {
            "location": location,
            "conditions": conditions,
            "household": household,
            "routine": routine,
            "focus": focus,
        }
    )


st.title("Urban Air Quality Assistant")
st.caption("Practical low-emission routines, indoor air hacks, and impact guidance for winter smog")

if "generated_plan" not in st.session_state:
    st.session_state["generated_plan"] = ""

preset_name = st.selectbox(
    "Choose a sample scenario",
    list(SCENARIO_PRESETS.keys()),
    help="Select a preset scenario to prefill the fields below.",
)
preset = get_preset_data(preset_name)

with st.form("air_quality_plan_form"):
    st.subheader("Scenario & Household Details")
    location = st.text_input("Location / Neighborhood", value=preset["location"])
    conditions = st.text_input("Smog / Air Quality Conditions", value=preset["conditions"])
    household = st.text_input("Household & Vulnerability Profile", value=preset["household"])
    routine = st.text_area("Daily Routine", value=preset["routine"])
    focus = st.text_input("Specific Question or Constraint", value=preset["focus"])
    submitted = st.form_submit_button("Generate Air Quality Plan", type="primary")

if submitted:
    if not location.strip() or not routine.strip():
        st.warning("Please enter at least a location and daily routine.")
    else:
        with st.spinner("Tailoring recommendations and impact estimates..."):
            try:
                st.session_state["generated_plan"] = get_cached_plan(
                    location.strip(),
                    conditions.strip(),
                    household.strip(),
                    routine.strip(),
                    focus.strip(),
                )
            except Exception as exc:
                st.error(f"Error generating plan: {exc}")

if st.session_state["generated_plan"]:
    st.subheader("Recommended Plan")
    st.markdown(st.session_state["generated_plan"])
