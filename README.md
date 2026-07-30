# 🏋️‍♂️ FitcO — AI Fitness Assistant

An AI-powered fitness web app that watches you work out through your webcam, counts reps, corrects your form, and coaches you through a chatbot — built with **Flask**, **Mediapipe pose estimation**, **YOLOv8**, and **Groq LLM**.

---

## ✨ Features

- 🧍 **Real-time pose detection & rep counting** — curls and squats, tracked live via Mediapipe
- 📐 **Form correction** — joint-angle analysis flags bad squat/curl posture as you move
- 🎥 **Live camera feed** with YOLOv8 object detection
- 🗣️ **Voice feedback** via text-to-speech (pyttsx3)
- 💬 **AI chatbot coach** — Groq-powered assistant for workout plans, diet advice, macros, and form questions
- 🍽️ **Diet & nutrition engine** — daily meal plans by goal (muscle gain / weight loss / maintenance), veg & non-veg
- 📊 **Dashboard, history & stats** — track sets, reps, and progress over time
- 🔐 **User accounts** — register/login/profile, backed by MySQL

---

## 🗂️ Project Structure

```
app.py                  # Flask app & routes (auth, dashboard, workout, chat)
ai_engine.py            # Groq-powered chatbot assistant
diet_engine.py          # Diet plan generation
workout_engine.py        # Workout plan generation
nutrition_data.py       # Nutrition reference data
modules/
  curl_counter.py       # Curl rep counting logic
  squat_corrector.py    # Squat form correction logic
  pose_detector.py      # Mediapipe pose wrapper
templates/              # Dashboard, history, profile, auth pages
static/                 # CSS/JS assets
```

---

## ⚡ Setup

### 1. Clone & install

```bash
git clone https://github.com/kushaalGJ/FitcOFinalProject.git
cd FitcOFinalProject
pip install -r requirements.txt
```

### 2. Configure environment

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key
```

You'll also need a MySQL database configured — see `config.json` / `config.yaml` for connection settings.

### 3. Run

```bash
python app.py
```

### Windows note

If you hit an `ImportError` about `_framework_bindings` or `DLL load failed`, install the **Microsoft Visual C++ Redistributable** (x64, VS 2015–2022).

---

## 🛠️ Tech Stack

Flask · Mediapipe · YOLOv8 (Ultralytics) · OpenCV · Groq · MySQL · pyttsx3
