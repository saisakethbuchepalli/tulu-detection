# -*- coding: utf-8 -*-
"""
Train CNN on full dataset (digits + alphabets)
Saves model.h5 and categories.pkl
"""

import numpy as np
import os
import cv2
import random
import pickle
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout

# -------------------------------
# Step 1: Dataset preparation
# -------------------------------
IMG_SIZE = 50
DATADIR = "dataset"
ignore_files = ['1 - Multipart', '2 - Unknown']

CATEGORIES = []
for directoryfile in os.listdir(DATADIR):
    if directoryfile in ignore_files:
        continue
    CATEGORIES.append(directoryfile)

print("Total Categories:", len(CATEGORIES))
print("Categories:", CATEGORIES)

# ✅ Save categories list for prediction
with open("categories.pkl", "wb") as f:
    pickle.dump(CATEGORIES, f)
print("Saved categories.pkl")

training_data = []

def create_training_data():
    for category in CATEGORIES:
        path = os.path.join(DATADIR, category)
        class_num = CATEGORIES.index(category)
        for img in os.listdir(path):
            try:
                img_array = cv2.imread(os.path.join(path, img), cv2.IMREAD_GRAYSCALE)
                img_array = cv2.equalizeHist(img_array)  # improve contrast
                new_array = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
                training_data.append([new_array, class_num])
            except Exception as e:
                pass

print("Preparing training data...")
create_training_data()
print("Total samples:", len(training_data))

# Shuffle for randomness
random.shuffle(training_data)

X = []
y = []

for features, label in training_data:
    X.append(features)
    y.append(label)

X = np.array(X).reshape(-1, IMG_SIZE, IMG_SIZE, 1) / 255.0  # normalize
y = np.array(y)

# Save dataset for reuse
with open("X.pickle", "wb") as f:
    pickle.dump(X, f)

with open("y.pickle", "wb") as f:
    pickle.dump(y, f)

print("Saved X.pickle and y.pickle")

# -------------------------------
# Step 2: Define CNN model
# -------------------------------
model = Sequential()

model.add(Conv2D(32, (3,3), activation='relu', input_shape=X.shape[1:]))
model.add(MaxPooling2D((2,2)))

model.add(Conv2D(64, (3,3), activation='relu'))
model.add(MaxPooling2D((2,2)))

model.add(Conv2D(128, (3,3), activation='relu'))
model.add(MaxPooling2D((2,2)))

model.add(Flatten())
model.add(Dense(128, activation='relu'))
model.add(Dropout(0.5))
model.add(Dense(len(CATEGORIES), activation='softmax'))

model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])

# -------------------------------
# Step 3: Train the model
# -------------------------------
print("Training model...")
history = model.fit(X, y, epochs=20, batch_size=32, validation_split=0.2)

# -------------------------------
# Step 4: Save the model
# -------------------------------
model.save("model.h5")
print("✅ Training complete. Model saved as model.h5")
import pickle

with open("categories.pkl", "wb") as f:
    pickle.dump(CATEGORIES, f)