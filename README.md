# Intelligent Cybersecurity Threat Detection — Prototype (Streamlit)

This repository contains a simple **Streamlit** prototype dashboard for the *Intelligent Cybersecurity Threat Detection* project.
The app is a demo and uses **synthetic data** to simulate network traffic, alerts, and detection logs.

## Files included
- `app.py` - main Streamlit app (run with `streamlit run app.py`)
- `data_generator.py` - helper to generate a synthetic CSV file
- `requirements.txt` - Python dependencies
- `assets/` - optional images used by the app (contains any generated images if available)

## How to run locally
1. Create a Python environment (recommended) and install requirements:
```bash
pip install -r requirements.txt
```
2. Run the app:
```bash
streamlit run app.py
```
3. Use the sidebar to toggle auto-refresh or press **Simulate Threat Event** to create an alert.

## Upload to GitHub
- Create a repository and push the project folder contents.
- To deploy on Streamlit Cloud: link your GitHub repo and configure `streamlit` as start command: `streamlit run app.py`

## Notes
- This is a demonstration — no real threat detection logic is included.
- Replace the synthetic data and add real ML model code when ready.
