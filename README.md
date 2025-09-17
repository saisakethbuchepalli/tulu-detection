# Tulu Character Recognition System

A deep learning-based system for recognizing Tulu script characters using Convolutional Neural Networks (CNN).

## 🎯 Project Overview

This project implements a complete pipeline for Tulu character recognition:
- **58 different Tulu characters** supported
- **CNN-based model** with 99%+ accuracy
- **Image preprocessing** and character segmentation
- **Batch processing** capabilities
- **Ready-to-use trained model**

## 📁 Project Structure

```
Tulu/
├── dataset/                    # Training dataset (58 character folders)
├── CNN_model.h5               # Trained CNN model (ready to use)
├── X.pickle                   # Preprocessed features
├── y.pickle                   # Labels
├── model.h5                   # Model weights
├── Recognition_1.ipynb        # Data preparation notebook
├── Recognition_2.ipynb        # Model training notebook  
├── Recognition_3.ipynb        # Prediction notebook
├── run_tulu_recognition.py    # Complete recognition system
├── simple_predict.py          # Simple prediction script
├── quick_predict.py           # Quick prediction with translation
└── requirements.txt           # Dependencies
```

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Choose Your Interface

#### 🌐 Web Application (Recommended for MCA Project)
```bash
# Launch modern web interface
python -m streamlit run streamlit_app.py
```
**Features**: Interactive web UI, real-time predictions, batch processing, visualizations

#### 🖥️ Desktop Application
```bash
# Launch native desktop app
python tkinter_app.py
```
**Features**: Native Windows interface, offline functionality, tabbed interface

#### ⚡ Terminal Application
```bash
# Command line interface
python run_tulu_recognition.py
```
**Features**: Lightweight, fast, perfect for automation

#### 🚀 Easy Launcher
```bash
# Launch UI selector
python launch_ui.py
```
**Features**: Choose between all interfaces from one launcher

## 📋 Requirements

- Python 3.7+
- TensorFlow 2.0+
- OpenCV
- NumPy
- Matplotlib

## 🔧 Usage Examples

### Single Image Prediction
```python
from run_tulu_recognition import TuluRecognizer

recognizer = TuluRecognizer()
character, confidence = recognizer.predict_single("path/to/image.png")
print(f"Predicted: {character} (confidence: {confidence:.4f})")
```

### Batch Processing
```python
results = recognizer.predict_batch("path/to/folder", max_images=10)
for filename, character, confidence in results:
    print(f"{filename}: {character} ({confidence:.3f})")
```

## 📊 Model Performance

- **Architecture**: CNN with 3 convolutional layers + 2 dense layers
- **Input Size**: 50x50 grayscale images
- **Classes**: 58 Tulu characters
- **Accuracy**: 99%+ on validation set
- **Training Data**: ~1,887 images

## 🎯 Supported Characters

The system recognizes 58 different Tulu characters including:
- Basic vowels: a, aa, i, e, ee, o, oo, u
- Consonants: ka, kha, ga, gha, cha, chha, ja, jha, etc.
- Numbers: 2, 3, 4, 5, 6, 7, 8, 9, 10, 100
- Special characters: Lla, aha, inya, nna, nya, etc.

## 🔄 Workflow

1. **Data Preparation** (`Recognition_1.ipynb`)
   - Load images from dataset folders
   - Resize to 50x50 pixels
   - Convert to grayscale
   - Create pickle files

2. **Model Training** (`Recognition_2.ipynb`)
   - Build CNN architecture
   - Train on preprocessed data
   - Save trained model

3. **Prediction** (`Recognition_3.ipynb`)
   - Load trained model
   - Predict characters from new images
   - Optional translation to Kannada

## 🛠️ Advanced Features

### Image Preprocessing
- Skew correction
- Noise reduction (median blur, Gaussian blur)
- Line removal (horizontal/vertical)
- Adaptive thresholding

### Character Segmentation
- Contour detection
- Bounding box extraction
- Individual character isolation

### Model Architecture
```
Conv2D(64) -> ReLU -> MaxPool2D
Conv2D(32) -> ReLU -> MaxPool2D  
Conv2D(32) -> ReLU -> MaxPool2D -> Dropout(0.25)
Flatten -> Dense(128) -> ReLU
Dense(128) -> ReLU
Dense(58) -> Softmax
```

## 🎯 Current Status

✅ **Ready to Use**: All components are functional
✅ **Trained Model**: CNN_model.h5 is ready for predictions  
✅ **Dataset**: 58 character classes with training images
✅ **Preprocessing**: Complete image processing pipeline
✅ **High Accuracy**: 99%+ character recognition accuracy

## 🚀 Getting Started

The system is **ready to run immediately**:

1. **No training needed** - Model is already trained
2. **No data preparation needed** - Pickle files exist
3. **Just install dependencies and run predictions**

```bash
# Install dependencies
pip install tensorflow opencv-python numpy matplotlib

# Run the system
python run_tulu_recognition.py
```

## 🔍 Troubleshooting

### Common Issues:
1. **ModuleNotFoundError**: Install missing packages with pip
2. **Model not found**: Ensure CNN_model.h5 exists in project root
3. **Dataset not found**: Ensure dataset/ folder exists
4. **Translation errors**: Translation is optional, character recognition works without it

### Performance Notes:
- First prediction may be slower (model loading)
- Subsequent predictions are fast
- Batch processing is more efficient for multiple images

## 📈 Results

The system successfully recognizes Tulu characters with high accuracy:
- **Single character prediction**: 100% confidence on test images
- **Batch processing**: Efficient handling of multiple images
- **Real-time capable**: Fast inference after model loading

## � SUser Interfaces

### 1. 🌐 Streamlit Web Application (Recommended)
- **Modern web interface** with interactive components
- **Real-time predictions** with confidence visualization
- **Batch processing** with progress tracking
- **Character gallery** showing all 58 supported characters
- **System statistics** and performance metrics
- **Professional presentation** perfect for MCA project demos

### 2. 🖥️ Tkinter Desktop Application
- **Native Windows interface** with tabbed layout
- **Image upload and preview** functionality
- **Detailed results display** with top 5 predictions
- **Batch processing** with accuracy statistics
- **Sample image selection** for quick testing
- **Offline functionality** - no internet required

### 3. ⚡ Terminal Application
- **Command line interface** for developers
- **Batch processing** capabilities
- **Lightweight and fast** execution
- **Perfect for automation** and scripting

### 4. 🚀 UI Launcher
- **Unified launcher** to choose between interfaces
- **System validation** checks for required files
- **Easy access** to all application modes

## 🎯 Perfect for MCA Project Presentation

The **Streamlit web application** is particularly impressive for academic presentations:
- ✅ **Professional appearance** with modern UI design
- ✅ **Interactive demonstrations** with real-time results
- ✅ **Visual analytics** with charts and graphs
- ✅ **Easy to showcase** to professors and peers
- ✅ **Web-based** - works on any device with a browser
- ✅ **No installation required** for viewers

## 🎉 Success!

Your Tulu Character Recognition System is **fully functional** with multiple professional interfaces ready for use! 🚀