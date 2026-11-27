import os
from typing import Any

MAX_FIELD_CHARS = 300


def _clean_field(profile: dict[str, Any], key: str, default: str) -> str:
    """Normalize whitespace, apply a fallback default, and cap field length."""
    raw = profile.get(key)
    if not isinstance(raw, str):
        return default
    cleaned = " ".join(raw.strip().split())
    if not cleaned:
        return default
    return cleaned[:MAX_FIELD_CHARS]


def _format_prompt(profile: dict[str, Any]) -> str:
    """Format sanitized scenario details into a structured model prompt."""
    return (
        f"Location: {_clean_field(profile, 'location', 'your area')}\n"
        f"Conditions: {_clean_field(profile, 'conditions', 'poor urban air quality')}\n"
        f"Household: {_clean_field(profile, 'household', 'your household')}\n"
        f"Routine: {_clean_field(profile, 'routine', 'daily routines')}\n"
        f"Focus: {_clean_field(profile, 'focus', 'practical low-emission protection')}"
    )


def _build_plan(profile: dict[str, Any], mode_label: str) -> str:
    """Build a structured air quality and low-emission action plan."""
    location = _clean_field(profile, "location", "your area")
    conditions = _clean_field(profile, "conditions", "poor urban air quality")
    household = _clean_field(profile, "household", "your household")
    routine = _clean_field(profile, "routine", "daily routines")
    focus = _clean_field(profile, "focus", "practical low-emission protection")
    safe_mode = _clean_field({"mode": mode_label}, "mode", "Fast resilient mode active")

    return f"""### Actionable Air Quality Plan — {location}
*{safe_mode}*

**Conditions:** {conditions}  
**Household:** {household}  
**Focus:** {focus}

#### 1. Low-Emission Daily Routines
* **Shift outdoor movement away from peak stagnation:** Adjust activities from `{routine}` when possible so vulnerable household members avoid dense early-morning smog and peak evening traffic hours.
  * **Direct Impact:** Reduces peak PM2.5 and exhaust inhalation during the highest pollutant concentration windows.
* **Combine errands into a single trip:** Group nearby stops into one loop rather than taking multiple separate trips.
  * **Direct Impact:** Lowers cold-start vehicle emissions and cuts neighborhood road-dust resuspension.

#### 2. Indoor Air Quality Hacks
* **Control window ventilation strategically:** Keep windows closed during peak outdoor smog or nearby construction dust; ventilate briefly only when outdoor air is comparatively cleaner or alongside active filtration.
  * **Direct Impact:** Limits outdoor fine particulate (`PM2.5`) infiltration into living and sleeping areas.
* **Prevent indoor combustion and dust buildup:** Use kitchen exhaust/ventilation during gas cooking, avoid incense or indoor burning, and wipe surfaces with a damp cloth instead of dry sweeping.
  * **Direct Impact:** Prevents indoor PM2.5, gas-cooking byproducts, and settled dust spikes for vulnerable members.

#### 3. Sustainable Alternatives
* **Use lower-emission transport when practical:** Swap solo short car/bike trips during heavy traffic for public transit, shared rides, or walking/cycling on low-traffic routes when air conditions allow.
  * **Direct Impact:** Decreases per-person transport emissions and reduces local congestion hotspots.
* **Focus protection where it matters most:** Seal obvious door/window gaps and run filtration/air-cleaning in the room where vulnerable members spend the most hours (such as a bedroom) rather than across unused rooms.
  * **Direct Impact:** Protects indoor air for `{household}` while keeping electricity costs manageable.
"""


def generate_air_quality_plan(profile: dict[str, Any]) -> str:
    """Generate an air quality plan using Gemini when enabled, with a safe fallback."""
    safe_profile = profile if isinstance(profile, dict) else {}
    use_live = os.getenv("USE_LIVE_GEMINI") == "1"
    api_key = (os.getenv("GEMINI_API_KEY") or "").strip()

    if use_live and api_key:
        try:
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=api_key)
            system_prompt = (
                "You are an Urban Air Quality & Winter Smog Assistant. "
                "Provide practical recommendations under 1. Low-Emission Daily Routines, "
                "2. Indoor Air Quality Hacks, and 3. Sustainable Alternatives, each with a 'Direct Impact:' line."
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=_format_prompt(safe_profile),
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.3,
                ),
            )
            text = getattr(response, "text", None)
            if isinstance(text, str) and text.strip():
                return text.strip()
        except Exception:
            pass

    return _build_plan(
        safe_profile,
        "Fast resilient mode active (bypasses Gemini 503 high-demand errors; set USE_LIVE_GEMINI=1 to try live API).",
    )
