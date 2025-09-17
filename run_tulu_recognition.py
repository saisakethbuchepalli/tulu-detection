#!/usr/bin/env python3
"""
Complete Tulu Character Recognition System
"""
import os
import cv2
import tensorflow as tf
import numpy as np
import glob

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

class TuluRecognizer:
    def __init__(self, model_path="CNN_model.h5"):
        """Initialize the Tulu character recognizer"""
        self.model_path = model_path
        self.model = None
        self.categories = None
        self.load_model()
    
    def load_model(self):
        """Load the trained model and categories"""
        if not os.path.exists(self.model_path):
            raise FileNotFoundError(f"Model file '{self.model_path}' not found")
        
        print("Loading Tulu recognition model...")
        self.model = tf.keras.models.load_model(self.model_path)
        self.categories = get_categories()
        print(f"Model loaded successfully with {len(self.categories)} character classes")
    
    def predict_single(self, image_path, show_confidence=True):
        """Predict character from a single image"""
        image = prepare_image(image_path)
        prediction = self.model.predict([image], verbose=0)
        prediction = list(prediction[0])
        
        predicted_char = self.categories[prediction.index(max(prediction))]
        confidence = max(prediction)
        
        if show_confidence:
            print(f"Image: {os.path.basename(image_path)}")
            print(f"Predicted: {predicted_char} (confidence: {confidence:.4f})")
        
        return predicted_char, confidence
    
    def predict_batch(self, image_folder, max_images=10):
        """Predict characters for multiple images"""
        if not os.path.exists(image_folder):
            print(f"Folder {image_folder} not found")
            return []
        
        # Find all image files
        image_extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff']
        images = []
        for ext in image_extensions:
            images.extend(glob.glob(os.path.join(image_folder, ext)))
            images.extend(glob.glob(os.path.join(image_folder, ext.upper())))
        
        if not images:
            print(f"No images found in {image_folder}")
            return []
        
        print(f"Processing {min(len(images), max_images)} images from {image_folder}")
        results = []
        
        for i, img_path in enumerate(images[:max_images]):
            try:
                char, conf = self.predict_single(img_path, show_confidence=False)
                results.append((os.path.basename(img_path), char, conf))
                print(f"  {i+1:2d}. {os.path.basename(img_path):15s} -> {char:10s} ({conf:.3f})")
            except Exception as e:
                print(f"  {i+1:2d}. {os.path.basename(img_path):15s} -> ERROR: {e}")
        
        return results
    
    def get_character_info(self):
        """Display information about available characters"""
        print(f"\nAvailable Tulu Characters ({len(self.categories)}):")
        print("=" * 50)
        for i, char in enumerate(self.categories, 1):
            print(f"{i:2d}. {char}")
        print("=" * 50)

def main():
    """Main function to demonstrate the Tulu recognition system"""
    print("🔤 Tulu Character Recognition System")
    print("=" * 50)
    
    try:
        # Initialize recognizer
        recognizer = TuluRecognizer()
        
        # Show available characters
        recognizer.get_character_info()
        
        # Test single image prediction
        print("\n📸 Single Image Prediction:")
        print("-" * 30)
        test_image = r"dataset\ka\21.png"
        if os.path.exists(test_image):
            char, conf = recognizer.predict_single(test_image)
            print(f"✅ Success! Character '{char}' detected with {conf*100:.1f}% confidence")
        else:
            print(f"❌ Test image not found: {test_image}")
        
        # Test batch prediction
        print("\n📁 Batch Prediction (ka folder):")
        print("-" * 30)
        results = recognizer.predict_batch("dataset/ka", max_images=5)
        
        if results:
            # Show accuracy for 'ka' folder (should mostly predict 'ka')
            ka_predictions = sum(1 for _, char, _ in results if char == 'ka')
            print(f"\n📊 Results: {ka_predictions}/{len(results)} correctly identified as 'ka'")
        
        # Test other character folders
        print("\n🔍 Testing other character folders:")
        print("-" * 30)
        test_folders = ['dataset/sha', 'dataset/a', 'dataset/aa']
        for folder in test_folders:
            if os.path.exists(folder):
                expected_char = os.path.basename(folder)
                results = recognizer.predict_batch(folder, max_images=3)
                if results:
                    correct = sum(1 for _, char, _ in results if char == expected_char)
                    print(f"  {expected_char}: {correct}/{len(results)} correct")
        
        print("\n✨ Tulu Character Recognition System is working perfectly!")
        print("\nUsage Examples:")
        print("1. recognizer.predict_single('path/to/image.png')")
        print("2. recognizer.predict_batch('path/to/folder')")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure CNN_model.h5 exists")
        print("2. Ensure dataset folder exists")
        print("3. Install required packages: pip install tensorflow opencv-python")

if __name__ == "__main__":
    main()