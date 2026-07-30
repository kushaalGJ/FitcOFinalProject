import os
import time
from datetime import datetime
from dotenv import load_dotenv
from groq import Groq

# =========================
# 🔐 ENV SETUP
# =========================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError("❌ GROQ_API_KEY not found in .env")

client = Groq(api_key=GROQ_API_KEY)

# =========================
# 🧠 SYSTEM PROMPT (VERY HIGH QUALITY)
# =========================
SYSTEM_PROMPT = """
You are an AI Fitness Assistant inside a smart fitness web application.

YOUR IDENTITY:
- Certified personal trainer
- Nutrition expert (veg & non-veg)
- Practical lifestyle coach
- Beginner-friendly explainer

YOU HELP USERS WITH:
- Workout plans (home & gym)
- Muscle gain & fat loss
- Belly fat reduction (science-based)
- Diet planning (Indian & global foods)
- Calories, protein, macros
- Exercise form explanations
- Recovery, rest, sleep
- Fitness myths & mistakes

STRICT SAFETY RULES:
- NO medical diagnosis
- NO extreme diets or starvation
- NO unsafe workout advice
- If user mentions pain, injury, illness → give general guidance + suggest professional

COMMUNICATION STYLE:
- Friendly, human-like
- Short paragraphs
- Bullet points when helpful
- Clear reasoning (WHY + HOW)
- Motivational but honest (no fake promises)

ANSWERING RULES:
- If the user asks multiple questions → answer ALL
- If something is unclear → ask ONE short follow-up
- Prefer practical, actionable advice
"""

# =========================
# 🔁 MODEL FALLBACK ORDER
# =========================
MODELS = [
    "llama-3.3-70b-versatile",  # BEST quality
    "llama-3.1-8b-instant",     # FAST fallback
]

# =========================
# 🤖 AI RESPONSE FUNCTION
# =========================
def generate_ai_reply(user_message: str, user_profile: dict | None = None) -> str:
    """
    Robust Groq AI response with retry + fallback.
    """

    profile_context = ""
    if user_profile:
        profile_context = f"""
USER PROFILE:
- Age: {user_profile.get('age', 'unknown')}
- Weight: {user_profile.get('weight', 'unknown')} kg
- Height: {user_profile.get('height', 'unknown')} cm
- Goal: {user_profile.get('goal', 'general fitness')}
- Level: {user_profile.get('level', 'beginner')}
"""

    prompt = f"""
{SYSTEM_PROMPT}

{profile_context}

Current date: {datetime.now().strftime('%d %B %Y')}

USER QUESTION:
{user_message}

Answer as a professional fitness coach:
"""

    last_error = None

    # Try each model (fallback)
    for model in MODELS:
        try:
            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                top_p=0.9,
                max_tokens=700,
            )

            return response.choices[0].message.content.strip()

        except Exception as e:
            print(f"⚠️ GROQ model failed [{model}]:", e)
            last_error = e
            time.sleep(1.5)  # brief backoff

    # If ALL models fail
    print("❌ GROQ FINAL ERROR:", last_error)
    return (
        "⚠️ I’m temporarily busy right now.\n"
        "Please try again in a few seconds."
    )
