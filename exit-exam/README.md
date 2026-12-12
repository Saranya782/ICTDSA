# Pokemon Type Predictor

A Flask web application that predicts a Pokémon's primary type from its combat statistics and physical attributes using a trained scikit-learn Random Forest pipeline.

## Project Structure

```text
exit-exam/
├── app.py                   # Flask application and prediction routes
├── pokemon_type_model.pkl   # Serialized model pipeline, label encoder, and feature list
├── requirements.txt         # Python dependencies
├── static/
│   └── style.css            # Application styling
└── templates/
    ├── index.html           # Home page
    ├── predict.html         # Input form for Pokémon stats
    └── result.html          # Predicted type result page
```

## Model & Features

The saved artifact (`pokemon_type_model.pkl`) contains:
- **Model:** `sklearn.pipeline.Pipeline` with `SimpleImputer(strategy='median')` and `RandomForestClassifier(n_estimators=300, random_state=42)`
- **Input Features:**
  - `hp` (0–255)
  - `attack` (0–190)
  - `defense` (0–250)
  - `height_dm` (height in decimeters, >= 0)
  - `weight_hg` (weight in hectograms, >= 0)
  - `base_experience` (>= 0)
- **Target Classes (18 types):** `bug`, `dark`, `dragon`, `electric`, `fairy`, `fighting`, `fire`, `flying`, `ghost`, `grass`, `ground`, `ice`, `normal`, `poison`, `psychic`, `rock`, `steel`, `water`

## Setup & Running Locally

1. **Create and activate a virtual environment** (Python 3.12):
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```
   > **Note:** `pokemon_type_model.pkl` was serialized with `scikit-learn==1.6.1`. If you encounter an unpickling `TypeError` on newer `scikit-learn` versions, install the matching version:
   > ```powershell
   > pip install scikit-learn==1.6.1
   > ```

3. **Run the Flask server:**
   ```powershell
   python app.py
   ```

4. Open **http://127.0.0.1:5000** in your browser.

## Routes

- `GET /` — Home page with overview and link to the prediction form
- `GET /predict` — Form to enter Pokémon stats
- `POST /predict` — Validates inputs, runs the model, and renders the predicted primary type
