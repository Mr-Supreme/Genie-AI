## Genie (aiproj) — Copilot Instructions

This file gives concise, project-specific guidance so an AI coding agent can be productive immediately.

High-level architecture
- Flask web app (`app.py`) serves a single-page UI in `templates/` and `static/`.
- Business logic and command handling live in `assistant.py` (exported `perform_task`, `AI_MODE`, `is_ai_available`).
- Optional continuous local voice listener runs separately (`voice_listener.py`) and calls `perform_task` locally.
- Local LLM integration: `assistant.py` talks to Ollama (Llama 3) at `http://localhost:11434` via `get_llama3_response` and `is_ai_available`.

Quick dev/run commands (project root)
- Create venv and install: `python -m venv .venv` then activate and `pip install -r requirements.txt`.
- Start backend: `python app.py` (Flask runs on `0.0.0.0:5000` and prints a local IP for mobile testing).
- Optional: start continuous listener in another terminal: `python voice_listener.py`.
- Ollama: use `python setup_ollama.py` to help install and verify Ollama/Llama3 (Windows requires manual steps; see `setup_ollama.py`).

Key integration points & conventions
- Endpoints:
  - `/get_response` accepts FormData key `user_input` and returns JSON `{ response, speak }` (frontend prefers `response`). See `app.py` and `static/script.js` (`sendMessage`).
  - `/ai_status` returns `{available, mode, model}`; `static/script.js` polls this to update the UI.
- `assistant.py` patterns:
  - Rule-based handling lives in `perform_task(query)`; use `elif` blocks for matching commands (see examples like `open notepad`, `time`, `wikipedia`).
  - Fallback to Llama3 is conditional: controlled by `AI_MODE` and `is_ai_available()`.
  - `get_llama3_response` posts to Ollama's `http://localhost:11434/api/chat` and expects `response.json()["message"]["content"]`.
  - TTS: server-side uses `pyttsx3` (`speak()`), while the client uses Web Speech API (`speechSynthesis`) in `static/script.js`.

Project-specific conventions to follow
- Keep new commands in `assistant.py` inside `perform_task`. Follow the existing style: normalize `query = query.lower().strip()` and use targeted `if/elif` checks before falling back to Llama.
- When adding features that affect the frontend, update `static/script.js` to handle the `response` vs `speak` fields and any UI banners (e.g., time banner logic).
- Avoid adding long-blocking operations to Flask request handlers; prefer returning quickly (the UI expects immediate JSON). If a new task must be long-running, consider backgrounding it or return an acceptance response.

Notes about dependencies & platform quirks
- `requirements.txt` contains `SpeechRecognition` and `pyttsx3`. PyAudio is intentionally excluded; browser-based voice is used instead. On Windows, `pyttsx3` is fine but native audio may require system TTS setup.
- Ollama/Llama3 is external and local: the app expects it on `localhost:11434`. The helper `setup_ollama.py` automates checks but on Windows instructs manual installation.

Quick code references (examples)
- Add a new command example: edit `assistant.py::perform_task` and follow the existing pattern:
  - check `if "open notepad" in query: ...`
- To call the LLM explicitly, use `get_llama3_response(prompt)`; check `is_ai_available()` first.
- Frontend sends requests from `static/script.js::sendMessage()` using FormData key `user_input` to `/get_response` and expects JSON `{response, speak}`.

Debugging tips
- If AI replies say "Llama 3 is not running": check Ollama with `curl http://localhost:11434/api/tags` or run `python setup_ollama.py`.
- Check Flask logs in the terminal where `python app.py` runs; `perform_task` prints some outputs (e.g., time printing).
- For voice issues, inspect browser DevTools console (frontend logs are verbose in `static/script.js`).

When to modify which file
- `assistant.py`: commands, LLM calls, and server-side TTS.
- `app.py`: HTTP endpoints only — keep logic minimal and forward to `assistant.py`.
- `static/script.js` & `templates/index.html`: UI, client-side TTS, and handling of `response`/`speak` fields.
- `setup_ollama.py`: helper for install/testing of Ollama (edit only if changing install flow).

If something's missing or ambiguous
- Ask for exact OS/network constraints (firewall, port usage) and whether Ollama will be provided in CI. Provide any missing API keys or external service details if the change requires them.

End of instructions — please review and tell me if you'd like more examples (unit tests for `assistant.perform_task`, a CI check for Ollama, or fleshed-out debugging steps for Windows firewall). 
