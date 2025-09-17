#!/usr/bin/env python3
"""
Tulu Character Recognition - Desktop Application (Tkinter)
Master of Computer Application Project
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import tensorflow as tf
import os
import glob
import threading
import time

class TuluRecognitionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Tulu Character Recognition System - MCA Project")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize variables
        self.model = None
        self.categories = None
        self.current_image = None
        self.current_image_path = None
        
        # Load model in background
        self.setup_ui()
        self.load_model_async()
    
    def setup_ui(self):
        """Setup the user interface"""
        # Main title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x', padx=10, pady=5)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="🔤 Tulu Character Recognition System",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(
            title_frame,
            text="Master of Computer Application Project - Advanced Deep Learning Solution",
            font=('Arial', 12),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        subtitle_label.pack()
        
        # Main content area
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left panel - Controls
        left_panel = tk.Frame(main_frame, bg='white', width=300, relief='raised', bd=2)
        left_panel.pack(side='left', fill='y', padx=(0, 5))
        left_panel.pack_propagate(False)
        
        # Right panel - Display
        right_panel = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_panel.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        self.setup_left_panel(left_panel)
        self.setup_right_panel(right_panel)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Loading model...")
        status_bar = tk.Label(
            self.root, 
            textvariable=self.status_var, 
            relief='sunken', 
            anchor='w',
            bg='#34495e',
            fg='white',
            font=('Arial', 10)
        )
        status_bar.pack(side='bottom', fill='x')
    
    def setup_left_panel(self, parent):
        """Setup left control panel"""
        # Model info section
        info_frame = tk.LabelFrame(parent, text="📊 Model Information", font=('Arial', 12, 'bold'), bg='white')
        info_frame.pack(fill='x', padx=10, pady=10)
        
        self.model_info_text = tk.Text(info_frame, height=6, width=35, font=('Arial', 9))
        self.model_info_text.pack(padx=5, pady=5)
        self.model_info_text.insert('1.0', "Model: Loading...\nCharacters: Loading...\nAccuracy: 99%+\nType: CNN\nInput: 50x50 pixels")
        self.model_info_text.config(state='disabled')
        
        # Image upload section
        upload_frame = tk.LabelFrame(parent, text="📤 Upload Image", font=('Arial', 12, 'bold'), bg='white')
        upload_frame.pack(fill='x', padx=10, pady=10)
        
        self.upload_btn = tk.Button(
            upload_frame,
            text="📁 Choose Image File",
            command=self.upload_image,
            bg='#3498db',
            fg='white',
            font=('Arial', 11, 'bold'),
            relief='flat',
            padx=20,
            pady=10
        )
        self.upload_btn.pack(pady=10)
        
        # Sample images section
        sample_frame = tk.LabelFrame(parent, text="🎯 Sample Images", font=('Arial', 12, 'bold'), bg='white')
        sample_frame.pack(fill='x', padx=10, pady=10)
        
        self.sample_var = tk.StringVar()
        self.sample_combo = ttk.Combobox(sample_frame, textvariable=self.sample_var, state='readonly')
        self.sample_combo.pack(pady=5, padx=5, fill='x')
        self.sample_combo.bind('<<ComboboxSelected>>', self.load_sample_image)
        
        # Prediction button
        self.predict_btn = tk.Button(
            parent,
            text="🚀 Recognize Character",
            command=self.predict_character,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief='flat',
            padx=20,
            pady=15,
            state='disabled'
        )
        self.predict_btn.pack(pady=20)
        
        # Batch processing section
        batch_frame = tk.LabelFrame(parent, text="📁 Batch Processing", font=('Arial', 12, 'bold'), bg='white')
        batch_frame.pack(fill='x', padx=10, pady=10)
        
        self.batch_folder_var = tk.StringVar()
        self.batch_combo = ttk.Combobox(batch_frame, textvariable=self.batch_folder_var, state='readonly')
        self.batch_combo.pack(pady=5, padx=5, fill='x')
        
        self.batch_btn = tk.Button(
            batch_frame,
            text="🔄 Process Folder",
            command=self.batch_process,
            bg='#f39c12',
            fg='white',
            font=('Arial', 10, 'bold'),
            relief='flat',
            state='disabled'
        )
        self.batch_btn.pack(pady=5)
    
    def setup_right_panel(self, parent):
        """Setup right display panel"""
        # Create notebook for tabs
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Image display tab
        self.image_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.image_frame, text="🖼️ Image & Results")
        
        # Results display tab
        self.results_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.results_frame, text="📊 Detailed Results")
        
        # Batch results tab
        self.batch_results_frame = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.batch_results_frame, text="📁 Batch Results")
        
        self.setup_image_tab()
        self.setup_results_tab()
        self.setup_batch_tab()
    
    def setup_image_tab(self):
        """Setup image display tab"""
        # Image display area
        self.image_label = tk.Label(self.image_frame, text="No image selected", bg='#ecf0f1', relief='sunken', bd=2)
        self.image_label.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Prediction result area
        result_frame = tk.Frame(self.image_frame, bg='white')
        result_frame.pack(fill='x', padx=20, pady=10)
        
        self.result_label = tk.Label(
            result_frame,
            text="Upload an image to get started",
            font=('Arial', 16),
            bg='white',
            fg='#7f8c8d'
        )
        self.result_label.pack()
        
        self.confidence_label = tk.Label(
            result_frame,
            text="",
            font=('Arial', 12),
            bg='white',
            fg='#27ae60'
        )
        self.confidence_label.pack()
    
    def setup_results_tab(self):
        """Setup detailed results tab"""
        # Results text area with scrollbar
        text_frame = tk.Frame(self.results_frame)
        text_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.results_text = tk.Text(text_frame, font=('Courier', 10), wrap='word')
        scrollbar = tk.Scrollbar(text_frame, orient='vertical', command=self.results_text.yview)
        self.results_text.configure(yscrollcommand=scrollbar.set)
        
        self.results_text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Clear button
        clear_btn = tk.Button(
            self.results_frame,
            text="🗑️ Clear Results",
            command=self.clear_results,
            bg='#95a5a6',
            fg='white',
            font=('Arial', 10),
            relief='flat'
        )
        clear_btn.pack(pady=5)
    
    def setup_batch_tab(self):
        """Setup batch processing results tab"""
        # Batch results area
        batch_text_frame = tk.Frame(self.batch_results_frame)
        batch_text_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.batch_text = tk.Text(batch_text_frame, font=('Courier', 10), wrap='word')
        batch_scrollbar = tk.Scrollbar(batch_text_frame, orient='vertical', command=self.batch_text.yview)
        self.batch_text.configure(yscrollcommand=batch_scrollbar.set)
        
        self.batch_text.pack(side='left', fill='both', expand=True)
        batch_scrollbar.pack(side='right', fill='y')
    
    def load_model_async(self):
        """Load model in background thread"""
        def load_model():
            try:
                # Load model
                self.model = tf.keras.models.load_model("CNN_model.h5")
                
                # Load categories
                CATEGORIES = []
                ignore_files = ['1 - Multipart', '2 - Unknown']
                DATADIR = 'dataset'
                
                for directoryfile in os.listdir(DATADIR):
                    if directoryfile in ignore_files:
                        continue
                    CATEGORIES.append(directoryfile)
                
                self.categories = sorted(CATEGORIES)
                
                # Update UI in main thread
                self.root.after(0, self.on_model_loaded)
                
            except Exception as e:
                self.root.after(0, lambda: self.on_model_error(str(e)))
        
        thread = threading.Thread(target=load_model, daemon=True)
        thread.start()
    
    def on_model_loaded(self):
        """Called when model is successfully loaded"""
        self.status_var.set("Model loaded successfully - Ready for recognition")
        
        # Update model info
        self.model_info_text.config(state='normal')
        self.model_info_text.delete('1.0', 'end')
        self.model_info_text.insert('1.0', f"""Model: CNN (Loaded ✓)
Characters: {len(self.categories)}
Accuracy: 99%+
Type: Convolutional Neural Network
Input: 50x50 grayscale pixels
Status: Ready for prediction""")
        self.model_info_text.config(state='disabled')
        
        # Enable buttons
        self.predict_btn.config(state='normal')
        self.batch_btn.config(state='normal')
        
        # Load sample images
        self.load_sample_options()
        
        # Load batch folder options
        self.load_batch_options()
    
    def on_model_error(self, error):
        """Called when model loading fails"""
        self.status_var.set(f"Error loading model: {error}")
        messagebox.showerror("Model Error", f"Failed to load model:\n{error}")
    
    def load_sample_options(self):
        """Load sample image options"""
        sample_images = []
        for char in self.categories[:10]:  # First 10 characters
            char_images = glob.glob(f"dataset/{char}/*.png")
            if char_images:
                sample_images.append(f"{char} - {os.path.basename(char_images[0])}")
        
        self.sample_combo['values'] = sample_images
        if sample_images:
            self.sample_combo.set("Select a sample image...")
    
    def load_batch_options(self):
        """Load batch processing folder options"""
        folders = [f for f in os.listdir("dataset") 
                  if os.path.isdir(os.path.join("dataset", f)) 
                  and f not in ['1 - Multipart', '2 - Unknown']]
        
        self.batch_combo['values'] = folders
        if folders:
            self.batch_combo.set("Select folder to process...")
    
    def upload_image(self):
        """Handle image upload"""
        file_path = filedialog.askopenfilename(
            title="Select Tulu Character Image",
            filetypes=[
                ("Image files", "*.png *.jpg *.jpeg *.bmp *.tiff"),
                ("PNG files", "*.png"),
                ("JPEG files", "*.jpg *.jpeg"),
                ("All files", "*.*")
            ]
        )
        
        if file_path:
            self.load_image(file_path)
    
    def load_sample_image(self, event=None):
        """Load selected sample image"""
        selection = self.sample_var.get()
        if selection and selection != "Select a sample image...":
            char = selection.split(" - ")[0]
            char_images = glob.glob(f"dataset/{char}/*.png")
            if char_images:
                self.load_image(char_images[0])
    
    def load_image(self, file_path):
        """Load and display image"""
        try:
            self.current_image_path = file_path
            
            # Load and display image
            image = Image.open(file_path)
            self.current_image = image.copy()
            
            # Resize for display
            display_image = image.copy()
            display_image.thumbnail((400, 400), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(display_image)
            
            # Update display
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo  # Keep a reference
            
            # Update result labels
            self.result_label.config(text=f"Image loaded: {os.path.basename(file_path)}")
            self.confidence_label.config(text="Click 'Recognize Character' to analyze")
            
            self.status_var.set(f"Image loaded: {os.path.basename(file_path)}")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image:\n{e}")
    
    def predict_character(self):
        """Predict character from current image"""
        if not self.current_image or not self.model:
            messagebox.showwarning("Warning", "Please load an image and ensure model is loaded")
            return
        
        try:
            self.status_var.set("Analyzing character...")
            self.root.update()
            
            # Prepare image
            img_array = np.array(self.current_image)
            if len(img_array.shape) == 3:
                img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            
            IMG_SIZE = 50
            resized = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
            processed = resized.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
            
            # Make prediction
            prediction = self.model.predict(processed, verbose=0)
            prediction = list(prediction[0])
            
            # Get top 5 results
            top_indices = sorted(range(len(prediction)), key=lambda i: prediction[i], reverse=True)[:5]
            
            # Display main result
            top_char = self.categories[top_indices[0]]
            top_confidence = prediction[top_indices[0]]
            
            self.result_label.config(
                text=f"Predicted Character: {top_char}",
                font=('Arial', 20, 'bold'),
                fg='#2c3e50'
            )
            
            confidence_color = '#27ae60' if top_confidence > 0.8 else '#f39c12' if top_confidence > 0.5 else '#e74c3c'
            self.confidence_label.config(
                text=f"Confidence: {top_confidence*100:.2f}%",
                fg=confidence_color,
                font=('Arial', 14, 'bold')
            )
            
            # Display detailed results
            self.results_text.insert('end', f"\n{'='*50}\n")
            self.results_text.insert('end', f"PREDICTION RESULTS - {time.strftime('%H:%M:%S')}\n")
            self.results_text.insert('end', f"{'='*50}\n")
            self.results_text.insert('end', f"Image: {os.path.basename(self.current_image_path)}\n")
            self.results_text.insert('end', f"Top Predicted Character: {top_char}\n")
            self.results_text.insert('end', f"Confidence: {top_confidence*100:.2f}%\n\n")
            
            self.results_text.insert('end', "Top 5 Predictions:\n")
            self.results_text.insert('end', "-" * 30 + "\n")
            
            for i, idx in enumerate(top_indices):
                char = self.categories[idx]
                conf = prediction[idx] * 100
                self.results_text.insert('end', f"{i+1:2d}. {char:10s} - {conf:6.2f}%\n")
            
            self.results_text.insert('end', "\n")
            self.results_text.see('end')
            
            self.status_var.set(f"Prediction complete: {top_char} ({top_confidence*100:.1f}%)")
            
        except Exception as e:
            messagebox.showerror("Prediction Error", f"Failed to predict character:\n{e}")
            self.status_var.set("Prediction failed")
    
    def batch_process(self):
        """Process batch of images"""
        selected_folder = self.batch_folder_var.get()
        if not selected_folder or selected_folder == "Select folder to process...":
            messagebox.showwarning("Warning", "Please select a folder to process")
            return
        
        if not self.model:
            messagebox.showwarning("Warning", "Model not loaded")
            return
        
        try:
            folder_path = os.path.join("dataset", selected_folder)
            
            # Find images
            image_extensions = ['*.png', '*.jpg', '*.jpeg', '*.bmp', '*.tiff']
            images = []
            for ext in image_extensions:
                images.extend(glob.glob(os.path.join(folder_path, ext)))
                images.extend(glob.glob(os.path.join(folder_path, ext.upper())))
            
            if not images:
                messagebox.showinfo("Info", "No images found in selected folder")
                return
            
            # Process images
            max_images = min(10, len(images))  # Limit to 10 images
            
            self.batch_text.insert('end', f"\n{'='*60}\n")
            self.batch_text.insert('end', f"BATCH PROCESSING - {time.strftime('%H:%M:%S')}\n")
            self.batch_text.insert('end', f"{'='*60}\n")
            self.batch_text.insert('end', f"Folder: {selected_folder}\n")
            self.batch_text.insert('end', f"Processing {max_images} images...\n\n")
            
            correct_predictions = 0
            total_confidence = 0
            
            for i, img_path in enumerate(images[:max_images]):
                self.status_var.set(f"Processing image {i+1}/{max_images}...")
                self.root.update()
                
                try:
                    # Load and process image
                    image = Image.open(img_path)
                    img_array = np.array(image)
                    if len(img_array.shape) == 3:
                        img_array = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
                    
                    IMG_SIZE = 50
                    resized = cv2.resize(img_array, (IMG_SIZE, IMG_SIZE))
                    processed = resized.reshape(-1, IMG_SIZE, IMG_SIZE, 1)
                    
                    # Predict
                    prediction = self.model.predict(processed, verbose=0)
                    prediction = list(prediction[0])
                    
                    predicted_char = self.categories[prediction.index(max(prediction))]
                    confidence = max(prediction)
                    total_confidence += confidence
                    
                    # Check if correct
                    is_correct = predicted_char == selected_folder
                    if is_correct:
                        correct_predictions += 1
                    
                    # Display result
                    status = "✓" if is_correct else "✗"
                    self.batch_text.insert('end', f"{i+1:2d}. {os.path.basename(img_path):20s} -> {predicted_char:10s} ({confidence*100:5.1f}%) {status}\n")
                    
                except Exception as e:
                    self.batch_text.insert('end', f"{i+1:2d}. {os.path.basename(img_path):20s} -> ERROR: {e}\n")
            
            # Summary
            accuracy = (correct_predictions / max_images) * 100
            avg_confidence = (total_confidence / max_images) * 100
            
            self.batch_text.insert('end', f"\n{'-'*60}\n")
            self.batch_text.insert('end', f"SUMMARY:\n")
            self.batch_text.insert('end', f"Images Processed: {max_images}\n")
            self.batch_text.insert('end', f"Correct Predictions: {correct_predictions}\n")
            self.batch_text.insert('end', f"Accuracy: {accuracy:.1f}%\n")
            self.batch_text.insert('end', f"Average Confidence: {avg_confidence:.1f}%\n")
            self.batch_text.insert('end', f"{'-'*60}\n\n")
            
            self.batch_text.see('end')
            self.status_var.set(f"Batch processing complete: {accuracy:.1f}% accuracy")
            
            # Switch to batch results tab
            self.notebook.select(self.batch_results_frame)
            
        except Exception as e:
            messagebox.showerror("Batch Processing Error", f"Failed to process batch:\n{e}")
            self.status_var.set("Batch processing failed")
    
    def clear_results(self):
        """Clear results text"""
        self.results_text.delete('1.0', 'end')
        self.status_var.set("Results cleared")

def main():
    """Main function to run the application"""
    root = tk.Tk()
    app = TuluRecognitionApp(root)
    
    # Center window on screen
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()