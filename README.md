# 🏨 3-Class Booking Prediction System (DEPI Project)

An end-to-end Machine Learning project and interactive **Streamlit** web application designed to predict customer booking outcomes across **three target classes**. The project spans the full data science lifecycle—from raw data auditing, cleaning, and feature preprocessing to 3-fold cross-validation, hyperparameter tuning, model evaluation, and web deployment.

---

## 📌 Project Overview

Customer booking behavior involves complex patterns across multiple features and potential outcomes. Instead of relying on a high-granularity 12-class setup, this project benchmarks and transitions to a structured **3-class classification formulation** (`baseline_12_vs_3_class_cv.csv`), significantly improving predictive stability, interpretability, and business usability.
### To use our model , please visit this link: https://newuserbookingprediction-6wwnxjrrxnddxathlbg3qq.streamlit.app/
### Key Highlights
- **End-to-End Pipeline:** Reproducible preprocessing (`preprocessor.joblib`), target label encoding (`label_encoder.joblib`), and inference using the best-performing trained classifier (`best_3class_booking_model.joblib`).
- **Rigorous Validation & Tuning:** Evaluated multiple candidate algorithms using **3-Fold Cross-Validation** (`cv_3fold_model_comparison.csv`) and systematic hyperparameter optimization (`cv_3fold_tuning_results.csv`).
- **Comprehensive Evaluation:** Tracked both overall test performance (`final_test_results.csv`) and granular per-class metrics (`final_test_per_class_metrics.csv`) summarized in `modeling_summary.json`.
- **Interactive Web Interface:** User-friendly Streamlit dashboard (`app.py`) enabling real-time predictions and exploration of model insights.

---

## 🔄 Machine Learning Workflow

1. **Data Auditing & Cleaning:** Inspected data quality, handled missing values/anomalies, and generated clean training and testing splits (`train_cleaned.csv`, `test_cleaned.csv`) alongside an audit report (`data_audit_summary.csv`).
2. **Exploratory Data Analysis (EDA):** Analyzed feature distributions, class imbalances, and key booking patterns in `Machine_Learning_Modeling_V0.5_Final_CV.ipynb`.
3. **Feature Engineering & Preprocessing:** Built and serialized a Scikit-Learn preprocessing pipeline (`preprocessor.joblib`) and label encoder (`label_encoder.joblib`) to ensure identical transformations during training and deployment.
4. **Model Selection & Hyperparameter Tuning:** Compared baseline 12-class vs. 3-class formulations, benchmarked multiple classifiers via 3-fold cross-validation, and tuned hyperparameters to select the optimal model.
5. **Final Testing & Deployment:** Validated the final model on unseen test data and integrated the artifacts into a production-ready Streamlit application.

---

## 🛠️ Tech Stack

- **Language:** Python
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Machine Learning & Preprocessing:** Scikit-Learn, Joblib
- **Web Framework:** Streamlit
- **Experimentation Environment:** Jupyter Notebook

---

## 📂 Project Structure

```text
Depi_Ass/
├── .streamlit/
│   └── config.toml                              # Streamlit UI and server configuration
├── Cleaned Data/
│   ├── data_audit_summary.csv                   # Data cleaning and audit summary
│   ├── label_encoder.joblib                     # Saved target label encoder
│   ├── preprocessor.joblib                      # Fitted preprocessing pipeline
│   ├── test_cleaned.csv                         # Cleaned test dataset
│   └── train_cleaned.csv                        # Cleaned training dataset
├── Modeling Results/
│   ├── baseline_12_vs_3_class_cv.csv            # 12-class vs. 3-class CV baseline comparison
│   ├── best_3class_booking_model.joblib         # Final trained 3-class booking model
│   ├── cv_3fold_model_comparison.csv            # 3-fold CV model comparison metrics
│   ├── cv_3fold_tuning_results.csv              # Hyperparameter tuning results
│   ├── final_test_per_class_metrics.csv         # Per-class test set evaluation metrics
│   ├── final_test_results.csv                   # Overall test set evaluation metrics
│   └── modeling_summary.json                    # Structured modeling summary & scores
├── Machine_Learning_Modeling_V0.5_Final_CV.ipynb  # Jupyter Notebook (EDA, modeling, CV & tuning)
├── app.py                                       # Main Streamlit web application
└── requirements.txt                             # Python dependencies
```

---

## ⚙️ Installation & Local Setup

1. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Streamlit application:**
   ```bash
   streamlit run app.py
   ```

---

## 🚀 Deployment (Streamlit Community Cloud)

1. Push all project files along with `requirements.txt` to your GitHub repository.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) using your GitHub account.
3. Click **Create app**, select your repository and branch (`main`), set the **Main file path** to `app.py` (or `Depi_Ass/app.py` if kept inside the subfolder), and click **Deploy!**.

---

## 👥 Team & Contributions

| Role / Responsibility | Team Member |
| :--- | :--- |
| **Data Preprocessing & Cleaning** | Mohamed Hesham Kashkoush |
| **Exploratory Data Analysis (EDA)** | Youssef Ahmed |
| **Feature Engineering & Selection** | Mariam |
| **Machine Learning Modeling** | Mazen Araby |
| **Model Evaluation & Optimization** | Yasmeen Srour |
| **Application & System Integration** | Doaa Hany |
