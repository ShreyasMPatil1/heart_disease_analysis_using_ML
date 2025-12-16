# Heart Disease Analysis Application

A professional, modular desktop application for heart disease prediction and analysis using machine learning, built with Tkinter and Python.

## Features
- User login/guest access
- Dashboard navigation
- Heart disease prediction form (13 features)
- Prediction result with health tips
- Prediction history (session + persistent)
- Graphs & stats (ROC, accuracy, heatmap)
- Admin panel (retrain model, upload data)
- Help/About section

## Project Structure
```
HeartDiseaseApp/
│
├── main.py                  # Entry point
├── gui/                     # All GUI modules
├── backend/                 # All backend logic
├── data/                    # Sample data, model, and user info
├── assets/                  # Images, icons, etc.
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Setup Instructions
1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the application:**
   ```bash
   python main.py
   ```

## Data Files
- `data/users.csv` — User credentials (username,password)
- `data/heart.csv` — Heart disease dataset (sample included)
- `data/predictions.csv` — Saved predictions

## Model
- The app uses a RandomForest or Logistic Regression model (trained on `heart.csv`).
- Retrain or update the model via the Admin Panel.

## Notes
- All features are modular and easy to extend.
- For demo, passwords are stored in plain text.

## Authors
- Developed by [Your Name]

## License
- For educational/demo use.
