#!/usr/bin/env python3
"""
Streamlit Web App for Tulu Character Recognition
"""
import streamlit as st
import os
import numpy as np
import tensorflow as tf
import cv2

# --------------------------
# Utility Functions
# --------------------------

IMG_SIZE = 50

def prepare_image(file_path):
    """Prepare image for prediction"""
    img_array = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
    if img_array is None:
        raise ValueError(f"Could not load image: {file_path}")
    img_array = cv2.equalizeHist(img_array)  # optional preprocessing
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255.0

def get_categories(dataset_dir='dataset'):
    """Load all character categories from dataset folder"""
    ignore_files = ['1 - Multipart', '2 - Unknown']
    if not os.path.exists(dataset_dir):
        raise FileNotFoundError(f"Dataset directory '{dataset_dir}' not found")
    
    categories = [d for d in os.listdir(dataset_dir) if d not in ignore_files]
    categories.sort()
    return categories

def load_model(model_path="CNN_model.h5"):
    """Load the trained CNN model"""
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file '{model_path}' not found")
    model = tf.keras.models.load_model(model_path)
    return model

# --------------------------
# Prediction Function
# --------------------------

def predict_character(image_path, model, categories):
    """Predict character from image with safety checks"""
    image = prepare_image(image_path)
    prediction = model.predict([image], verbose=0)[0]

    # Safety check: prediction length matches categories
    if len(prediction) != len(categories):
        raise ValueError(f"Prediction length ({len(prediction)}) does not match categories ({len(categories)})")

    class_index = int(np.argmax(prediction))
    confidence = float(prediction[class_index])

    if class_index < 0 or class_index >= len(categories):
        predicted_char = "Unknown"
    else:
        predicted_char = categories[class_index]

    return predicted_char, confidence, prediction

# --------------------------
# Streamlit Functions
# --------------------------

def single_image_recognition(model, categories):
    """Streamlit single image upload & prediction"""
    uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
    if uploaded_file is None:
        return

    # Save uploaded image temporarily
    temp_dir = "temp"
    os.makedirs(temp_dir, exist_ok=True)
    temp_file_path = os.path.join(temp_dir, uploaded_file.name)
    with open(temp_file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    try:
        predicted_char, confidence, prediction = predict_character(temp_file_path, model, categories)

        st.success(f"Predicted Character: {predicted_char}")
        st.info(f"Confidence: {confidence*100:.2f}%")

        # Show top 3 predictions
        sorted_indices = sorted(range(len(prediction)), key=lambda i: prediction[i], reverse=True)
        st.write("Top 3 Predictions:")
        for i in range(min(3, len(sorted_indices))):
            idx = sorted_indices[i]
            st.write(f"{i+1}. {categories[idx]} : {prediction[idx]*100:.2f}%")

    except Exception as e:
        st.error(f"Error: {e}")
    finally:
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)

# --------------------------
# Main Streamlit App
# --------------------------

def main():
    st.set_page_config(page_title="Tulu Character Recognition", layout="centered")
    st.title("📝 Tulu Character Recognition")
    st.write("Upload a handwritten Tulu character image and the model will predict the character.")

    # Load model and categories
    try:
        model = load_model("CNN_model.h5")
        categories = get_categories("dataset")
        st.info(f"Model loaded successfully with {len(categories)} categories")
    except Exception as e:
        st.error(f"Error loading model or categories: {e}")
        return

    # Single image prediction
    single_image_recognition(model, categories)

# --------------------------
# Run the App
# --------------------------

if __name__ == "__main__":
    main()
