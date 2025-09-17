#!/usr/bin/env python3
"""
Quick prediction script for Tulu character recognition
"""
import os
import cv2
import tensorflow as tf
import numpy as np

def prepare_image(file_path):
    """Prepare image for prediction"""
    IMG_SIZE = 50
    img_array = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
    if img_array is None:
        raise ValueError(f"Could not load image: {file_path}")
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1)

def get_categories():
    """Get all character categories"""
    CATEGORIES = []
    ignore_files = ['1 - Multipart', '2 - Unknown']
    DATADIR = 'dataset'
    
    if not os.path.exists(DATADIR):
        raise FileNotFoundError(f"Dataset directory '{DATADIR}' not found")
    
    for directoryfile in os.listdir(DATADIR):
        if directoryfile in ignore_files:
            continue
        CATEGORIES.append(directoryfile)
    
    return sorted(CATEGORIES)

def predict_character(image_path, model_path="CNN_model.h5"):
    """Predict character from image"""
    # Load model
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model file '{model_path}' not found")
    
    model = tf.keras.models.load_model(model_path)
    
    # Get categories
    categories = get_categories()
    
    # Prepare image
    image = prepare_image(image_path)
    
    # Make prediction
    prediction = model.predict([image])
    prediction = list(prediction[0])
    
    # Get predicted character
    predicted_char = categories[prediction.index(max(prediction))]
    confidence = max(prediction)
    
    return predicted_char, confidence

if __name__ == "__main__":
    # Example usage
    test_image = r"dataset\ka\21.png"  # Change this to your image path
    
    try:
        char, conf = predict_character(test_image)
        print(f"Predicted character: {char}")
        print(f"Confidence: {conf:.4f}")
        
        # Optional: Translate to Kannada script
        try:
            from googletrans import Translator
            translator = Translator()
            translated = translator.translate(char, dest='kn').text
            print(f"Kannada translation: {translated}")
        except ImportError:
            print("Google Translate not available. Install with: pip install googletrans==3.1.0a0")
        except Exception as e:
            print(f"Translation failed: {e}")
            print("Note: Translation is optional - character recognition is working correctly!")
            
    except Exception as e:
        print(f"Error: {e}")