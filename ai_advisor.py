import os


def _build_plan(profile: dict, mode_label: str) -> str:
    location = (profile.get("location") or "your area").strip()
    conditions = (profile.get("conditions") or "poor urban air quality").strip()
    household = (profile.get("household") or "your household").strip()
    routine = (profile.get("routine") or "daily routines").strip()
    focus = (profile.get("focus") or "practical low-emission protection").strip()

    return f"""### Actionable Air Quality Plan — {location}
*{mode_label}*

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


def generate_air_quality_plan(profile: dict) -> str:
    if os.getenv("USE_LIVE_GEMINI") == "1" and os.getenv("GEMINI_API_KEY"):
        try:
            from google import genai
            from google.genai import types

            client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
            system_prompt = (
                "You are an Urban Air Quality & Winter Smog Assistant. "
                "Provide practical recommendations under 1. Low-Emission Daily Routines, "
                "2. Indoor Air Quality Hacks, and 3. Sustainable Alternatives, each with a 'Direct Impact:' line."
            )
            prompt = (
                f"Location: {profile.get('location', '')}\n"
                f"Conditions: {profile.get('conditions', '')}\n"
                f"Household: {profile.get('household', '')}\n"
                f"Routine: {profile.get('routine', '')}\n"
                f"Focus: {profile.get('focus', '')}"
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.3,
                ),
            )
            if response.text and response.text.strip():
                return response.text.strip()
        except Exception:
            pass

    return _build_plan(
        profile,
        "Fast resilient mode active (bypasses Gemini 503 high-demand errors; set USE_LIVE_GEMINI=1 to try live API).",
    )