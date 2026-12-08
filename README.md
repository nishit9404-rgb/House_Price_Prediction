# Indian House Price Prediction using Machine Learning

## Project Overview

The **Indian House Price Prediction** project is a Machine Learning application that predicts estimated house prices based on property details such as city, area, number of bedrooms, bathrooms, property age, floor number, parking spaces, and furnishing status.

The project uses Python, Pandas, NumPy, Scikit-learn, Matplotlib, Seaborn, and Streamlit.

Two Machine Learning algorithms are implemented:
- Linear Regression
- Random Forest Regressor

A Streamlit web application allows users to enter property details and receive an estimated house price.

## Project Objectives

- Analyze house price data.
- Explore and visualize property information.
- Understand relationships between property features and prices.
- Train Machine Learning regression models.
- Evaluate model performance.
- Predict house prices using new property details.
- Build an interactive web application using Streamlit.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical operations |
| Pandas | Data analysis and manipulation |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Joblib | Saving and loading trained models |
| Streamlit | Web application |

## Dataset Information

The project uses a CSV dataset named `data.csv`.

**Dataset size:** 1,200 records and 9 columns.

### Dataset Features

| Column | Description |
|---|---|
| city | City where the property is located |
| area_sqft | Property area in square feet |
| bedrooms | Number of bedrooms |
| bathrooms | Number of bathrooms |
| property_age_years | Age of the property |
| floor_number | Floor number |
| parking_spaces | Number of parking spaces |
| furnishing_status | Furnishing condition |
| price_inr | House price in Indian Rupees (target variable) |

### Cities Included

- Ahmedabad
- Bengaluru
- Mumbai
- Pune
- Surat
- Vadodara

### Furnishing Categories

- Furnished
- Semi-Furnished
- Unfurnished

**Note:** The dataset's original source and market-data verification have not been established. Predictions should be treated as educational estimates, not verified real-estate valuations.

## Machine Learning Workflow

1. Import required Python libraries.
2. Load the dataset using Pandas.
3. Explore the dataset using `head()`, `info()`, and `describe()`.
4. Check missing values and duplicate records.
5. Perform data visualization.
6. Separate input features (`X`) and target variable (`y`).
7. Convert categorical variables using One-Hot Encoding.
8. Split the dataset into training and testing sets.
9. Train Linear Regression.
10. Train Random Forest Regressor.
11. Evaluate and compare model performance.
12. Save the trained model using Joblib.
13. Predict house prices using new property details.

## Data Visualization

The project includes:

- Properties by City — Count Plot
- House Price Distribution — Histogram
- Area vs House Price — Scatter Plot
- House Price Correlation — Heatmap

## Machine Learning Algorithms

### 1. Linear Regression

Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values.

In this project, it learns the relationship between property features and house prices.

### 2. Random Forest Regressor

Random Forest Regressor is an ensemble Machine Learning algorithm that combines multiple decision trees to generate predictions.

The project compares its performance with Linear Regression.

## Model Evaluation

The following evaluation metrics are used:

| Metric | Description |
|---|---|
| MAE | Mean Absolute Error |
| MSE | Mean Squared Error |
| RMSE | Root Mean Squared Error |
| R² Score | Coefficient of Determination |

These metrics help evaluate and compare the prediction performance of the models.

## Project Structure

```text
House_Price_Prediction/
│
├── data.csv
├── 1.ipynb
├── app.py
├── house_price_model.pkl
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

```bash
cd House-Price-Prediction
```

### Step 3: Install Required Libraries

```bash
python -m pip install numpy pandas matplotlib seaborn scikit-learn streamlit joblib
```

### Step 4: Run the Jupyter Notebook

Open `1.ipynb` using Jupyter Notebook or VS Code.

Run the notebook cells in order to explore the dataset, train the models, evaluate performance, and save the trained model.

### Step 5: Run the Streamlit Application

Make sure `data.csv`, `app.py`, and `house_price_model.pkl` are present in the project folder.

Run:

```bash
python -m streamlit run app.py
```

The Streamlit application will open in your web browser.

## Streamlit Application Features

- Displays dataset information.
- Shows a preview of the dataset.
- Displays properties by city.
- Visualizes house price distribution.
- Allows users to enter property details.
- Predicts estimated house prices.
- Displays the predicted price in Indian Rupees (₹).

## Example Property Input

| Property Feature | Example |
|---|---|
| City | Ahmedabad |
| Area | 1500 sq. ft. |
| Bedrooms | 3 |
| Bathrooms | 2 |
| Property Age | 5 years |
| Floor Number | 3 |
| Parking Spaces | 1 |
| Furnishing Status | Furnished |

The application uses the trained Random Forest model to generate an estimated house price.

## Future Improvements

- Use verified real-estate market datasets.
- Add more cities and property features.
- Improve model accuracy through hyperparameter tuning.
- Compare additional regression algorithms.
- Improve the Streamlit user interface.
- Deploy the application online.
- Add interactive price analysis and visualizations.

## Disclaimer

This project is developed for educational and Machine Learning practice purposes.

The predicted house prices depend on the dataset and the trained model. They are not guaranteed to represent actual property market prices.

## Author

**Your Name**

Machine Learning Project

**Technologies:** Python | Machine Learning | Scikit-learn | Streamlit