import os
import streamlit as st
from ai_advisor import generate_air_quality_plan
from presets import SCENARIO_PRESETS

st.set_page_config(page_title="Urban Air Quality Assistant", layout="centered")

FORM_FIELDS = ("location", "conditions", "household", "routine", "focus")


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
    live_mode: bool,
) -> str:
    """Return a cached air quality plan for normalized inputs and runtime mode."""
    _ = live_mode
    return generate_air_quality_plan(
        {
            "location": location,
            "conditions": conditions,
            "household": household,
            "routine": routine,
            "focus": focus,
        }
    )


def _sync_preset_to_state(preset: dict) -> None:
    """Copy preset values into session state for form widgets."""
    for field in FORM_FIELDS:
        st.session_state[f"field_{field}"] = preset.get(field, "")


def _on_preset_change() -> None:
    """Synchronize form inputs when the user picks a different scenario."""
    selected_name = st.session_state.get("preset_selector")
    if selected_name in SCENARIO_PRESETS:
        st.session_state["active_preset"] = selected_name
        _sync_preset_to_state(get_preset_data(selected_name))


def _on_reset_click() -> None:
    """Restore active scenario defaults and clear any previously generated plan."""
    active_name = st.session_state.get("active_preset") or list(SCENARIO_PRESETS.keys())[0]
    _sync_preset_to_state(get_preset_data(active_name))
    st.session_state["generated_plan"] = ""


def _is_live_mode_enabled() -> bool:
    """Check whether live Gemini mode is enabled via environment variables."""
    return os.getenv("USE_LIVE_GEMINI") == "1" and bool(
        (os.getenv("GEMINI_API_KEY") or "").strip()
    )


st.title("Urban Air Quality Assistant")
st.caption(
    "Practical low-emission routines, indoor air hacks, and impact guidance for winter smog"
)
st.caption(
    "Workflow: 1) Choose a sample scenario, 2) Review or edit household details "
    "(Location / Neighborhood and Daily Routine are required), "
    "3) Select 'Generate Air Quality Plan' to read recommendations."
)

if "generated_plan" not in st.session_state:
    st.session_state["generated_plan"] = ""

if "active_preset" not in st.session_state:
    first_preset_name = list(SCENARIO_PRESETS.keys())[0]
    st.session_state["active_preset"] = first_preset_name
    _sync_preset_to_state(get_preset_data(first_preset_name))

st.selectbox(
    "Choose a sample scenario",
    list(SCENARIO_PRESETS.keys()),
    key="preset_selector",
    on_change=_on_preset_change,
    help="Select a preset scenario to populate the form fields below.",
)

with st.form("air_quality_plan_form"):
    st.subheader("Scenario & Household Details")
    location = st.text_input(
        "Location / Neighborhood (Required)",
        key="field_location",
        max_chars=150,
        help="Required. Enter the city, district, or neighborhood experiencing smog or air quality shifts.",
    )
    conditions = st.text_input(
        "Smog / Air Quality Conditions",
        key="field_conditions",
        max_chars=250,
        help="Optional. Describe AQI level, PM2.5, smoke, dust, or weather conditions.",
    )
    household = st.text_input(
        "Household & Vulnerability Profile",
        key="field_household",
        max_chars=200,
        help="Optional. Mention household members, children, older adults, or respiratory sensitivities.",
    )
    routine = st.text_area(
        "Daily Routine (Required)",
        key="field_routine",
        max_chars=300,
        help="Required. List regular travel times, errands, outdoor walks, or cooking habits.",
    )
    focus = st.text_input(
        "Specific Question or Constraint",
        key="field_focus",
        max_chars=250,
        help="Optional. Specify budget limits, electricity concerns, or priority actions.",
    )
    submitted = st.form_submit_button(
        "Generate Air Quality Plan",
        type="primary",
        help="Generate tailored low-emission routines, indoor air hacks, and impact notes.",
    )

st.button(
    "Reset to Selected Scenario",
    key="reset_scenario_button",
    on_click=_on_reset_click,
    help="Restore the form fields to the currently chosen preset and clear the displayed plan.",
)

if submitted:
    missing_fields = []
    if not location.strip():
        missing_fields.append("Location / Neighborhood")
    if not routine.strip():
        missing_fields.append("Daily Routine")

    if missing_fields:
        st.warning(
            "Please complete the required field(s) before generating a plan: "
            + ", ".join(missing_fields)
            + "."
        )
    else:
        with st.spinner("Tailoring recommendations and impact estimates..."):
            try:
                st.session_state["generated_plan"] = get_cached_plan(
                    location.strip(),
                    conditions.strip(),
                    household.strip(),
                    routine.strip(),
                    focus.strip(),
                    _is_live_mode_enabled(),
                )
            except Exception:
                st.error(
                    "Unable to generate a plan right now. Please check your inputs and try again."
                )

if st.session_state["generated_plan"]:
    st.subheader("Recommended Plan")
    st.success("Actionable air quality plan ready below. Scroll down to read all sections.")
    st.markdown(st.session_state["generated_plan"])
