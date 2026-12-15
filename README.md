# ⚙️ Machine Failure Prediction System

An interactive Machine Learning application that predicts potential machine failures based on operating conditions using a tuned Decision Tree Classifier.

## 🚀 Project Overview

Machine failures can lead to unexpected downtime, production losses, and maintenance costs.

This project uses machine learning to analyze machine operating parameters and predict whether a machine is likely to experience failure.

The application provides an interactive dashboard built with Streamlit, allowing users to enter machine parameters and receive instant predictions.

## 🌐 Live Demo

🚀 [**Try Machine Failure Prediction App**]
link: https://machine-failure-prediction-4prm5cjg6a3vnphyhdh5r5.streamlit.app/


## ✨ Features

- Interactive and professional Streamlit dashboard.
- Machine failure and no-failure prediction.
- Model-estimated failure probability.
- Machine operating parameter analysis.
- Prediction history tracking.
- Downloadable prediction reports in CSV format.
- Tuned Decision Tree classification pipeline.

## 📊 Input Parameters

| Feature                 | Description                    |
| ----------------------- | ------------------------------ |
| Type                    | Machine quality type (L, M, H) |
| Air Temperature [K]     | Surrounding air temperature    |
| Process Temperature [K] | Machine process temperature    |
| Rotational Speed [rpm]  | Machine rotational speed       |
| Torque [Nm]             | Operating torque               |
| Tool Wear [min]         | Accumulated tool wear          |

## 🧠 Machine Learning Workflow

1. Data loading and exploration.
2. Data preprocessing using `ColumnTransformer`.
3. Categorical encoding using `OneHotEncoder`.
4. Decision Tree classification.
5. Hyperparameter tuning using `GridSearchCV`.
6. Model evaluation using classification metrics.
7. Model serialization using Joblib.
8. Deployment using Streamlit.

## 📈 Model Performance

| Evaluation Metric |   Score |
| ----------------- | ------: |
| Training Accuracy | 99.075% |
| Testing Accuracy  |  98.30% |
| Precision         |  77.42% |
| Recall            |  70.59% |
| F1 Score          |  73.85% |

### Confusion Matrix

|                   | Predicted No Failure | Predicted Failure |
| ----------------- | -------------------: | ----------------: |
| Actual No Failure |                 1918 |                14 |
| Actual Failure    |                   20 |                48 |

**Note:** Accuracy alone does not fully describe performance because failure cases are less frequent than normal cases. Recall and F1-score are also important for evaluating failure detection.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Plotly

## 📁 Project Structure

```text
Machine-Failure-Prediction/
│
├── app.py
├── machine_failure_model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vamshi-M-113/Machine-Failure-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Machine-Failure-Prediction
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
streamlit run app.py
```

## 💡 Application Usage

1. Open the Machine Failure Prediction dashboard.
2. Select the machine type.
3. Enter the machine operating parameters.
4. Click **Analyze Machine Condition**.
5. View the predicted machine condition and estimated failure probability.
6. Visit Prediction History to review and download previous predictions.

## 🎯 Project Objective

The objective is to demonstrate how machine learning can support predictive maintenance by identifying potential machine failures from operating data.

## ⚠️ Disclaimer

This project is developed for educational and demonstration purposes. Predictions are based on patterns learned from historical data and should not be treated as guaranteed real-world failure probabilities or as a replacement for professional machine inspection.

## 👨‍💻 Author

**Machapathri Vamshi**

- 💼 LinkedIn: [Machapathri Vamshi](https://www.linkedin.com/in/vamshi-machapathri/)
- 🚀 Streamlit App: https://machine-failure-prediction-4prm5cjg6a3vnphyhdh5r5.streamlit.app/

---

⭐ If you find this project interesting, feel free to explore the repository!
