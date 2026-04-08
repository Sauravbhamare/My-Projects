import streamlit as st
import tensorflow as tf
import numpy as np
from PIL import Image

# Load model
model = tf.keras.models.load_model("bike_car_model.h5")

# Title
st.title("🚗 Car vs 🏍 Bike Detection using CNN")

st.write("Upload an image to detect Car or Bike")

# Upload file
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:

    # Show image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # Preprocess image
    img = image.resize((64,64))
    img = np.array(img)
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    # Predict
    prediction = model.predict(img)

    # Result
    if prediction[0][0] >= 0.5:
        st.success("🚗 Prediction: Car")
    else:
        st.success("🏍 Prediction: Bike")

    st.write("Prediction value:", prediction[0][0])