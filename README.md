# Machine Failure Prediction System

An interactive machine learning application that predicts potential machine failures using operating parameters.

## Project Overview

This project uses a tuned Decision Tree Classifier to predict whether a machine is likely to experience failure based on its operating conditions.

## 🌐 Live Demo

🚀 [**Try Machine Failure Prediction App**](YOUR_STREAMLIT_APP_URL)

## Features

- Interactive Streamlit dashboard
- Machine operating parameter inputs
- Failure and no-failure predictions
- Model-estimated failure probability
- Prediction history
- Downloadable CSV prediction reports

## Input Features

- Machine Type (L, M, H)
- Air Temperature (K)
- Process Temperature (K)
- Rotational Speed (rpm)
- Torque (Nm)
- Tool Wear (min)

## Machine Learning Workflow

1. Data preprocessing using ColumnTransformer
2. Categorical encoding using OneHotEncoder
3. Decision Tree classification
4. Hyperparameter tuning using GridSearchCV
5. Model evaluation
6. Model deployment using Streamlit

## Model Performance

| Metric            |   Score |
| ----------------- | ------: |
| Training Accuracy | 99.075% |
| Testing Accuracy  |  98.30% |
| Precision         |  77.42% |
| Recall            |  70.59% |
| F1 Score          |  73.85% |

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Plotly

## Run Locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Important Note

This application provides machine-learning predictions for educational and demonstration purposes. Predictions are not a guarantee of actual machine condition and should not replace professional machine inspections.
