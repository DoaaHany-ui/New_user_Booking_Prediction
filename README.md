# ✈️ New User First Booking Prediction

An AI-powered machine learning project that predicts the most likely destination category for a new Airbnb user's first booking based on their profile and available activity data.

## 📌 Project Overview

The **New User First Booking Prediction** project aims to analyze new user information and predict which destination category they are most likely to book for their first Airbnb experience.

The project uses supervised machine learning and a multiclass classification approach to identify patterns in user behavior and estimate destination preferences.

It is based on the **Airbnb New User Bookings** dataset from the Kaggle competition.

## 🎯 Project Objectives

- Predict the destination category of a new user's first booking.
- Analyze user demographic and registration information.
- Explore patterns in user behavior and booking preferences.
- Compare machine learning classification models.
- Display prediction results and probability scores through a user-friendly interface.

## 📊 Dataset

**Dataset:** Airbnb New User Bookings

**Source:** [Kaggle – Airbnb New User Bookings](https://www.kaggle.com/competitions/airbnb-recruiting-new-user-bookings)

The dataset includes information such as:

- User demographic information.
- Account creation and first activity dates.
- Signup methods and channels.
- Device and browser information.
- User session activity.
- First booking destination labels.

### Target Variable

The target variable represents the destination category associated with the user's first booking.

It includes 12 possible outcomes, including `NDF` (No Destination Found).

## 🧠 Machine Learning Approach

This project follows a supervised multiclass classification workflow.

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Data Preprocessing
6. Model Training
7. Model Evaluation
8. Prediction and Results Visualization

### Evaluation Metric

The original Kaggle competition uses **NDCG@5 (Normalized Discounted Cumulative Gain at 5)** to evaluate ranked destination predictions.

Additional classification metrics may be used during model comparison.

## 🛠️ Technologies

The following tools and technologies are planned for the project:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data analysis |
| Scikit-learn | Machine learning |
| Jupyter Notebook | Model development |
| Git & GitHub | Version control |

The final implementation may include additional tools depending on the selected application architecture.

## 🖥️ Application Features

The proposed application interface includes:

- **User Authentication:** Sign in and create an account.
- **Dashboard:** Overview of the prediction application.
- **Prediction:** Enter user information and generate a destination prediction.
- **Prediction Results:** Display the most likely destination and probability estimates.
- **Insights:** Explore destination distributions and relevant data insights.
- **History:** Review previous predictions.

*These are proposed application features; availability depends on the final implementation.*

## 📁 Project Structure

```text
New-User-First-Booking-Prediction/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── src/
│   ├── data_preprocessing.py
│   ├── feature_engineering.py
│   ├── model_training.py
│   └── prediction.py
│
├── models/
│
├── app/
│
├── docs/
│   ├── project_planning.pdf
│   ├── stakeholder_analysis.pdf
│   └── erd.pdf
│
├── requirements.txt
├── README.md
└── .gitignore
```

*This is a suggested repository structure. Update it to match the actual files in the repository.*

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### 2. Navigate to the Project Directory

```bash
cd New-User-First-Booking-Prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Project

Run the notebooks in the `notebooks/` directory to explore the dataset, preprocess the data, and train the machine learning models.

Application startup instructions will be added after the application framework and entry point are finalized.

## 👥 Team Members

This project is developed by a team of six students as part of the **Digital Egypt Pioneers Initiative (DEPI)**.

| Team Member | Role |
|---|---|
| Team Member 1 | Project Management |
| Team Member 2 | Data Analysis |
| Team Member 3 | Data Preprocessing |
| Team Member 4 | Machine Learning |
| Team Member 5 | Model Evaluation |
| Team Member 6 | Application Development |

*Replace the placeholders with the actual team members and assigned responsibilities.*

## 📈 Expected Outcomes

- A trained multiclass classification model.
- Destination prediction with ranked probabilities.
- Analysis of user behavior and destination preferences.
- A user-friendly prediction application.
- A documented and reproducible machine learning workflow.

## ⚠️ Disclaimer

This project is an educational machine learning prototype. It does not connect to Airbnb's live booking system and does not create real reservations.

Predictions are estimates generated from the available dataset and should not be considered guaranteed booking outcomes.

## 📄 License

This project is developed for educational purposes as part of DEPI. Add an appropriate open-source license if you intend to distribute the source code publicly.

---

**Developed as part of the Digital Egypt Pioneers Initiative (DEPI).**
