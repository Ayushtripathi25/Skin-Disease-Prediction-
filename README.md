# Skin Disease Prediction - Packaged Project

This packaged project contains frontend, backend (Flask), and ML training code.

## Structure
skin-disease-prediction/
├── backend/                 # Flask app
├── frontend/                # Static site
├── ml_model/                # Training script
├── download_kaggle_dataset.py
├── requirements.txt
└── README.md

## Quick start (Windows)

1. Open a terminal (VS Code integrated terminal recommended).
2. Create and activate a virtual environment:
```
cd backend
python -m venv venv
venv\Scripts\activate
cd ..
```
3. Install requirements:
```
pip install -r requirements.txt
```
4. (Optional) Download a Kaggle dataset (you must have kaggle API set up):
```
python download_kaggle_dataset.py --dataset "kmader/skin-cancer-mnist-ham10000" --output "ml_model/data"
```
Replace the dataset slug with the Kaggle dataset you want.

5. Train the model (will save to backend/utils/skin_model.h5):
```
cd ml_model
python train_model.py   # or python train_model.py "ml_model/data" 20
```

6. Run the backend:
```
cd ../backend
python app.py
```

7. Open `frontend/index.html` in a browser or use Live Server extension.

## Notes
- The Kaggle downloader uses the `kaggle` CLI. Follow Kaggle instructions to place your `kaggle.json` at `~/.kaggle/kaggle.json` or authenticate.
- Training may take significant time and require GPU for speed.
- The `/api/predict` endpoint is a placeholder — extend it to accept images and run `model.predict`.
