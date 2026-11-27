import streamlit as st
from ai_advisor import generate_air_quality_plan
from presets import SCENARIO_PRESETS

st.set_page_config(page_title="Urban Air Quality Assistant", layout="centered")


@st.cache_data(show_spinner=False)
def get_preset_data(name: str) -> dict:
    """Return cached preset configuration for the selected scenario."""
    return SCENARIO_PRESETS[name]


@st.cache_data(ttl=3600, show_spinner=False)
def get_cached_plan(
    location: str,
    conditions: str,
    household: str,
    routine: str,
    focus: str,
) -> str:
    """Return a cached air quality plan for normalized input values."""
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
st.caption(
    "Practical low-emission routines, indoor air hacks, and impact guidance for winter smog"
)

if "generated_plan" not in st.session_state:
    st.session_state["generated_plan"] = ""

preset_name = st.selectbox(
    "Choose a sample scenario",
    list(SCENARIO_PRESETS.keys()),
    help="Select a preset scenario to prefill the form fields below.",
)
preset = get_preset_data(preset_name)

with st.form("air_quality_plan_form"):
    st.subheader("Scenario & Household Details")
    location = st.text_input(
        "Location / Neighborhood",
        value=preset["location"],
        max_chars=150,
        help="Enter the city, district, or neighborhood experiencing smog or air quality shifts.",
    )
    conditions = st.text_input(
        "Smog / Air Quality Conditions",
        value=preset["conditions"],
        max_chars=250,
        help="Describe AQI level, PM2.5, smoke, dust, or weather conditions.",
    )
    household = st.text_input(
        "Household & Vulnerability Profile",
        value=preset["household"],
        max_chars=200,
        help="Mention household members, children, older adults, or respiratory sensitivities.",
    )
    routine = st.text_area(
        "Daily Routine",
        value=preset["routine"],
        max_chars=300,
        help="List regular travel times, errands, outdoor walks, or cooking habits.",
    )
    focus = st.text_input(
        "Specific Question or Constraint",
        value=preset["focus"],
        max_chars=250,
        help="Specify budget limits, electricity concerns, or priority actions.",
    )
    submitted = st.form_submit_button(
        "Generate Air Quality Plan",
        type="primary",
        help="Generate tailored low-emission routines, indoor air hacks, and impact notes.",
    )

if submitted:
    if not location.strip() or not routine.strip():
        st.warning("Please provide both a location and a daily routine before generating a plan.")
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
            except Exception:
                st.error(
                    "Unable to generate a plan right now. Please check your inputs and try again."
                )

if st.session_state["generated_plan"]:
    st.subheader("Recommended Plan")
    st.success("Actionable air quality plan ready below.")
    st.markdown(st.session_state["generated_plan"])
