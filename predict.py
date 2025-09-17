# predict.py
import cv2
import numpy as np
import tensorflow as tf
import pickle

IMG_SIZE = 50

def prepare_image(file_path):
    img_array = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
    img_array = cv2.equalizeHist(img_array)   # match preprocessing
    new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
    return new_array.reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255.0

# Load model
model = tf.keras.models.load_model("model.h5")

# Load categories
with open("categories.pkl", "rb") as f:
    CATEGORIES = pickle.load(f)

# Test prediction
image_path = "test.png"   # change to your test image
prepared_img = prepare_image(image_path)

prediction = model.predict(prepared_img)
class_index = np.argmax(prediction)
predicted_label = CATEGORIES[class_index]

print("Predicted Index:", class_index)
print("Predicted Label:", predicted_label)
