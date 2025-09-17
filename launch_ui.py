#!/usr/bin/env python3
"""
Tulu Character Recognition - UI Launcher
Master of Computer Application Project
"""

import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

class UILauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("Tulu Character Recognition - UI Launcher")
        self.root.geometry("600x400")
        self.root.configure(bg='#2c3e50')
        
        self.setup_ui()
    
    def setup_ui(self):
        """Setup the launcher UI"""
        # Title
        title_label = tk.Label(
            self.root,
            text="🔤 Tulu Character Recognition System",
            font=('Arial', 24, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title_label.pack(pady=30)
        
        subtitle_label = tk.Label(
            self.root,
            text="Master of Computer Application Project",
            font=('Arial', 14),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        subtitle_label.pack(pady=10)
        
        # Description
        desc_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=2)
        desc_frame.pack(pady=20, padx=40, fill='x')
        
        desc_text = """
Advanced Deep Learning System for Tulu Character Recognition
• 58 Different Tulu Characters Supported
• 99%+ Recognition Accuracy
• CNN-based Neural Network
• Real-time Character Analysis
        """
        
        desc_label = tk.Label(
            desc_frame,
            text=desc_text,
            font=('Arial', 12),
            fg='white',
            bg='#34495e',
            justify='left'
        )
        desc_label.pack(pady=15, padx=20)
        
        # UI Options
        options_frame = tk.Frame(self.root, bg='#2c3e50')
        options_frame.pack(pady=30)
        
        # Streamlit Web App Button
        streamlit_btn = tk.Button(
            options_frame,
            text="🌐 Launch Web Application\n(Streamlit - Recommended)",
            command=self.launch_streamlit,
            bg='#3498db',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief='flat',
            padx=30,
            pady=20,
            width=25,
            height=3
        )
        streamlit_btn.pack(pady=10)
        
        # Tkinter Desktop App Button
        tkinter_btn = tk.Button(
            options_frame,
            text="🖥️ Launch Desktop Application\n(Tkinter - Traditional)",
            command=self.launch_tkinter,
            bg='#e74c3c',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief='flat',
            padx=30,
            pady=20,
            width=25,
            height=3
        )
        tkinter_btn.pack(pady=10)
        
        # Terminal App Button
        terminal_btn = tk.Button(
            options_frame,
            text="⚡ Run Terminal Version\n(Command Line)",
            command=self.launch_terminal,
            bg='#f39c12',
            fg='white',
            font=('Arial', 14, 'bold'),
            relief='flat',
            padx=30,
            pady=20,
            width=25,
            height=3
        )
        terminal_btn.pack(pady=10)
        
        # Footer
        footer_label = tk.Label(
            self.root,
            text="Choose your preferred interface to start character recognition",
            font=('Arial', 10),
            fg='#bdc3c7',
            bg='#2c3e50'
        )
        footer_label.pack(side='bottom', pady=20)
    
    def launch_streamlit(self):
        """Launch Streamlit web application"""
        try:
            messagebox.showinfo(
                "Launching Web App", 
                "Starting Streamlit web application...\n\n"
                "• The app will open in your default web browser\n"
                "• URL: http://localhost:8501\n"
                "• Press Ctrl+C in terminal to stop the server"
            )
            
            # Launch Streamlit
            subprocess.Popen([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch Streamlit app:\n{e}")
    
    def launch_tkinter(self):
        """Launch Tkinter desktop application"""
        try:
            messagebox.showinfo(
                "Launching Desktop App",
                "Starting Tkinter desktop application...\n\n"
                "• Native desktop interface\n"
                "• No browser required\n"
                "• Full offline functionality"
            )
            
            # Launch Tkinter app
            subprocess.Popen([sys.executable, "tkinter_app.py"])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch Tkinter app:\n{e}")
    
    def launch_terminal(self):
        """Launch terminal application"""
        try:
            messagebox.showinfo(
                "Launching Terminal App",
                "Starting terminal application...\n\n"
                "• Command line interface\n"
                "• Lightweight and fast\n"
                "• Perfect for batch processing"
            )
            
            # Launch terminal app
            subprocess.Popen([sys.executable, "run_tulu_recognition.py"])
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to launch terminal app:\n{e}")

def main():
    """Main function"""
    # Check if required files exist
    required_files = ["CNN_model.h5", "streamlit_app.py", "tkinter_app.py", "run_tulu_recognition.py"]
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        root = tk.Tk()
        root.withdraw()  # Hide main window
        messagebox.showerror(
            "Missing Files",
            f"The following required files are missing:\n\n" + 
            "\n".join(f"• {f}" for f in missing_files) +
            "\n\nPlease ensure all project files are in the current directory."
        )
        return
    
    # Launch UI
    root = tk.Tk()
    app = UILauncher(root)
    
    # Center window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()