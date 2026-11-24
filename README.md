# Airbnb New User Bookings — Data Cleaning & Preprocessing

## What Each File Is For (Guide for Teammates)

### 1. Notebook
- **`01_Data_Cleaning_and_Preprocessing.ipynb`**: The complete pipeline (data audit, row-level cleaning, train/val split, and leak-free preprocessing) + the Decisions Log table at the bottom.

### 2. Inside `cleaned_data/` (Outputs Ready for the Team)
**`train_cleaned.csv` & `test_cleaned.csv`**: Clean, human-readable datasets (for the **EDA & Visualization** teammate).
**`data_audit_summary.csv`**: Full missing-value and anomaly summary table of the raw data (for the **Documentation & Report** teammate).
**`preprocessor.joblib`**: Saved `ColumnTransformer` fit strictly on `X_train` (`random_state=42`) to impute and encode new data without leakage (for the **Modeling** teammate).
**`label_encoder.joblib`**: Saved `LabelEncoder` mapping the 12 destination countries to numbers `0–11` (for the **Modeling** teammate).

### 3. Inside `raw_data/`
Original Kaggle CSV files (`train_users_2.csv`, `test_users.csv`, etc.). Download from Kaggle and place here before running the notebook.