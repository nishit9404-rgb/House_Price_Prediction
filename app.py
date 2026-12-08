
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import joblib

# App title
st.title("Indian House Price Prediction")

st.write("House Price Prediction using Machine Learning")

# Read dataset
df = pd.read_csv("data.csv")

# Load trained model
saved_data = joblib.load("house_price_model.pkl")

model = saved_data["model"]

columns = saved_data["columns"]

# Dataset information
st.header("Dataset Information")

st.write("Total Records:", df.shape[0])

st.write("Total Columns:", df.shape[1])

# Show dataset
st.subheader("Dataset Preview")

st.dataframe(df.head(20))

# City-wise properties
st.subheader("Properties by City")

fig, ax = plt.subplots()

sns.countplot(data=df, x="city", ax=ax)

plt.xticks(rotation=45)

st.pyplot(fig)

# Price distribution
st.subheader("House Price Distribution")

fig, ax = plt.subplots()

sns.histplot(df["price_inr"], kde=True, ax=ax)

st.pyplot(fig)

# User input
st.header("Enter Property Details")

city = st.selectbox(
    "Select City",
    sorted(df["city"].unique())
)

area = st.number_input(
    "Area (Square Feet)",
    min_value=1,
    max_value=int(df["area_sqft"].max()),
    value=int(df["area_sqft"].median())
)

bedrooms = st.selectbox(
    "Bedrooms",
    sorted(df["bedrooms"].unique())
)

bathrooms = st.selectbox(
    "Bathrooms",
    sorted(df["bathrooms"].unique())
)

age = st.number_input(
    "Property Age (Years)",
    min_value=0,
    max_value=int(df["property_age_years"].max()),
    value=5
)

floor = st.number_input(
    "Floor Number",
    min_value=0,
    max_value=int(df["floor_number"].max()),
    value=3
)

parking = st.selectbox(
    "Parking Spaces",
    sorted(df["parking_spaces"].unique())
)

furnishing = st.selectbox(
    "Furnishing Status",
    sorted(df["furnishing_status"].unique())
)

# Prediction
if st.button("Predict House Price"):

    input_data = pd.DataFrame([{
        "city": city,
        "area_sqft": area,
        "bedrooms": bedrooms,
        "bathrooms": bathrooms,
        "property_age_years": age,
        "floor_number": floor,
        "parking_spaces": parking,
        "furnishing_status": furnishing
    }])

    input_data = pd.get_dummies(
        input_data,
        columns=["city", "furnishing_status"],
        dtype=int
    )

    input_data = input_data.reindex(
        columns=columns,
        fill_value=0
    )

    prediction = model.predict(input_data)

    st.success("Prediction Completed!")

    st.subheader("Estimated House Price")

    st.title("₹ " + format(prediction[0], ",.2f"))

    st.caption(
        "This is an educational estimate based on the "
        "provided dataset, not a verified market valuation."
    )
