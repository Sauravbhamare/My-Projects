import streamlit as st
import pickle
import numpy as np

# -------------------------------
# Load Model Safely
# -------------------------------
try:
    model = pickle.load(open("Electronics_sales.pkl", "rb"))
except Exception as e:
    st.error(f"Error loading model: {e}")
    st.stop()

st.set_page_config(page_title="Electronics Purchase Prediction", layout="centered")

st.title("Electronics Purchase Prediction")
st.write("Fill in the customer and product details below:")


col1, col2 = st.columns(2)

with col1:
    product_category = st.selectbox(
        "Product Category",
        ["Smartphones", "Smart Watches", "Tablets", "Laptops", "Headphones"]
    )

    product_brand = st.selectbox(
        "Product Brand",
        ["Other Brands", "Samsung", "Sony", "HP", "Apple"]
    )

    product_price = st.number_input(
        "Product Price",
        min_value=0.0,
        step=1.0
    )

with col2:
    customer_age = st.number_input(
        "Customer Age",
        min_value=10,
        max_value=100,
        step=1
    )

    customer_gender = st.selectbox(
        "Customer Gender",
        ["Male", "Female"]
    )

    purchase_frequency = st.number_input(
        "Purchase Frequency",
        min_value=0,
        step=1
    )

    customer_satisfaction = st.slider(
        "Customer Satisfaction (1-5)",
        1, 5
    )


category_dict = {
    "Smartphones": 0,
    "Smart Watches": 1,
    "Tablets": 2,
    "Laptops": 3,
    "Headphones": 4
}

brand_dict = {
    "Other Brands": 0,
    "Samsung": 1,
    "Sony": 2,
    "HP": 3,
    "Apple": 4
}

gender_dict = {
    "Male": 0,
    "Female": 1
}


if st.button("Predict"):

    input_data = np.array([[
        category_dict[product_category],
        brand_dict[product_brand],
        float(product_price),
        float(customer_age),
        gender_dict[customer_gender],
        float(purchase_frequency),
        float(customer_satisfaction)
    ]], dtype=float)

    try:
        prediction = model.predict(input_data)

        # If model supports probability
        if hasattr(model, "predict_proba"):
            probability = model.predict_proba(input_data)
            confidence = probability[0][prediction[0]]
        else:
            confidence = None

        if prediction[0] == 1:
            st.success("✅ Customer Will Purchase")
        else:
            st.error("❌ Customer Will Not Purchase")

        if confidence is not None:
            st.info(f"Prediction Confidence: {confidence:.2%}")

    except Exception as e:
        st.error(f"Prediction error: {e}")