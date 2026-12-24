# MediBuddy Insurance Data Analytics & Prediction

## Project Overview

This project focuses on analyzing medical insurance data to identify patterns influencing insurance charges and developing a Machine Learning model to predict insurance expenses.

The project was completed as part of the Data Analyst Internship at **Sclaria**.

## Objectives

- Analyze insurance customer data.
- Perform data cleaning and preprocessing.
- Conduct Exploratory Data Analysis (EDA).
- Identify relationships between customer attributes and insurance charges.
- Build and evaluate Machine Learning regression models.
- Tune the XGBoost model using RandomizedSearchCV.
- Develop a standalone insurance charge prediction script.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Jupyter Notebook
- Joblib
- Excel

## Project Structure

```text
medibuddy-insurance-analysis/
│
├── MediBuddy_Insurance_Analysis.ipynb
├── medi_buddy_predictor.py
├── best_medi_buddy_pipeline_model.pkl
├── MediBuddy_Final_Feature_Importance.xlsx
├── MediBuddy_Feature_Importance.xlsx
├── requirements.txt
├── .gitignore
└── README.md
```

## Exploratory Data Analysis

The analysis explores:

1. Gender-wise insurance charges.
2. Average and median insurance charges.
3. Region-wise insurance charges.
4. Number of children and insurance charges.
5. BMI and insurance charges.
6. Smoking status and insurance charges.
7. Age and insurance charges.
8. BMI categories and insurance charges.

## Machine Learning Models

The following regression models were developed and evaluated:

- Linear Regression
- Random Forest Regressor
- XGBoost Regressor
- Hyperparameter-tuned XGBoost Pipeline

## Final Model Performance

The leakage-safe tuned XGBoost pipeline achieved the following results on the held-out test dataset:

| Metric | Result |
|---|---:|
| MAE | ₹2,489.39 |
| RMSE | ₹4,296.73 |
| R² Score | 88.11% |

## Feature Importance

Smoking-related features were the most influential in the final model's feature-importance analysis, followed by BMI and age.

Feature importance represents model reliance and does not establish causation.

## Running the Project

### 1. Clone the repository

```bash
git clone (https://github.com/CalixxHub/medibuddy-insurance-analysis)
```

### 2. Navigate to the project directory

```bash
cd medibuddy-insurance-analysis
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the prediction script

```bash
python medi_buddy_predictor.py
```

## Sample Prediction

Example customer input:

- Age: 30
- Sex: Male
- BMI: 27.5
- Children: 1
- Smoker: No
- Region: Southeast

Predicted insurance charges:

**₹5,413.84**

This is a model prediction for demonstration purposes, not an actual insurance quote.

## Project Deliverables

- Exploratory data analysis notebook.
- Trained XGBoost pipeline.
- Standalone prediction script.
- Feature-importance analysis.
- Model evaluation and comparison.

## Disclaimer

This project is intended for educational and analytical purposes. Model predictions should not be treated as actual insurance quotes or used as the sole basis for insurance decisions.

## Acknowledgement

Completed as part of the Data Analyst Internship at Sclaria.