# 🏠 House Price Prediction using Machine Learning

A Machine Learning project that predicts house prices based on various housing features. This project demonstrates the complete Machine Learning workflow, including data preprocessing, exploratory data analysis (EDA), feature engineering, model training, and performance evaluation using multiple regression algorithms.

---

# 📖 Project Overview

The goal of this project is to build and compare multiple regression models to predict house prices accurately.

The project follows an end-to-end Machine Learning pipeline:

- Data Collection
- Data Exploration
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Train-Test Split
- Model Training
- Model Evaluation
- Model Comparison

---

# 🎯 Objective

Predict the selling price of a house using various features such as:

- Area
- Number of Bedrooms
- Number of Bathrooms
- Stories
- Parking
- Air Conditioning
- Furnishing Status
- Other housing-related attributes

---

# 📂 Project Structure

```text
HousePricePrediction/
│
├── datasets/
│   └── Housing.csv
│
├── model/
│   ├── house_price_model.pkl
│   ├── scaler.pkl
│   ├── feature_columns.pkl
│   └── model_name.pkl
│
├── app.py
├── train_model.ipynb
├── requirements.txt
└── README.md
```
---


# 📊 Dataset Information

The dataset contains various numerical and categorical features related to residential properties.

### Example Features

| Feature | Description |
|----------|-------------|
| area | House area (square feet) |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| stories | Number of floors |
| parking | Parking spaces |
| airconditioning | Air Conditioning availability |
| furnishingstatus | Furnishing status |
| price | Target Variable |

---

# ⚙️ Technologies Used

- Python
- Jupyter Notebook

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

---

# 🔍 Exploratory Data Analysis (EDA)

The notebook includes:

- Dataset Shape
- Dataset Information
- Missing Value Analysis
- Statistical Summary
- Data Types
- Correlation Analysis
- Histograms
- Boxplots
- Pairplots
- Distribution Plots
- Heatmaps

---

# 🛠 Feature Engineering

Feature engineering includes:

- Creating new features
- Preparing categorical variables
- Data preprocessing
- Feature selection

---

# 🔄 Data Preprocessing

The following preprocessing techniques were applied:

- Missing Value Checking
- One-Hot Encoding
- Standardization using StandardScaler
- Train-Test Split

---

# 🤖 Machine Learning Models

The following regression models are trained and compared:

- Linear Regression
- Random Forest Regressor

---

# 📈 Model Evaluation

Each model is evaluated using:

- RMSE (Root Mean Squared Error)
- MAE (Mean Absolute Error)
- R² Score

These metrics are used to compare model performance and identify the best-performing model.

---

# 🚀 Workflow

```
Dataset
   │
   ▼
Data Cleaning
   │
   ▼
EDA
   │
   ▼
Feature Engineering
   │
   ▼
One-Hot Encoding
   │
   ▼
Feature Scaling
   │
   ▼
Train-Test Split
   │
   ▼
Model Training
   │
   ▼
Prediction
   │
   ▼
Model Evaluation
```

---

# ▶️ How to Run

## 1. Clone the repository

```bash
git clone 
```

## 2. Move into the project folder

```bash
cd 
```

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Open Jupyter Notebook

```bash
jupyter notebook
```

Open:

```
train_model.ipynb
```

Run all cells.

---

# 📌 Results

The project compares multiple regression algorithms and evaluates them using RMSE, MAE, and R² Score to determine the best-performing model for house price prediction.

---

# 📚 Learning Outcomes

Through this project, you will learn:

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- One-Hot Encoding
- Feature Scaling
- Machine Learning Regression
- Model Evaluation
- Model Comparison
- End-to-End Machine Learning Workflow

---

# 📄 License

This project is intended for educational and learning purposes.

---

# 👨‍💻 Author

**Ayush Boghara**

- Aspiring AI/ML Engineer
- Python Developer
- Data Science Enthusiast