# Car Prediction System

A simple car price prediction web app (Flask) that loads a pre-trained model and exposes a POST `/predict` endpoint and a minimal UI.

## Contents
- `application.py` — Flask app that serves a form and the `/predict` endpoint.
- `LinearRegressionModel.pkl` — trained model (pipeline) used for prediction.
- `Cleaned quikr_car.csv` — cleaned dataset used for training.
- `quikr_predictor.ipynb` — notebook used to clean data and train the model.
- `templates/index.html`, `static/css/style.css` — minimal UI (can be removed if you prefer API-only).

## Quick Start (Windows PowerShell)
1. Clone the repo and change to project directory:
   ```powershell
   git clone <URL>  # optional if you're creating local repo first
   cd car_predition_system
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate
   ```
3. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
4. Run the app:
   ```powershell
   python application.py
   ```
5. Open the UI in a browser:
   - http://127.0.0.1:5000

## Predict (API)
Send a POST to `/predict` with form fields:
- `company` (string)
- `car_models` (string)
- `year` (int)
- `fuel_type` (string)
- `kilo_driven` (int)

Example curl:
```bash
curl -X POST \
  -F "company=maruti" \
  -F "car_models=alto" \
  -F "year=2015" \
  -F "fuel_type=Petrol" \
  -F "kilo_driven=30000" \
  http://127.0.0.1:5000/predict
```

## Reproducibility
- To retrain the model, open `quikr_predictor.ipynb` and run the cells; it will save `LinearRegressionModel.pkl` and `Cleaned quikr_car.csv`.

## Notes
- This repo currently includes the cleaned dataset and trained model for convenience. If you prefer to keep the repository small, consider removing these files or using Git LFS for large binaries.

## License
MIT — see `LICENSE` file.
