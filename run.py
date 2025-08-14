#!/usr/bin/env python3
"""
StudyMate Application Runner
Simple script to start the StudyMate Flask application
"""

import os
import sys
import subprocess

def check_requirements():
    """Check if required packages are installed"""
    try:
        import flask
        import PyPDF2
        import transformers
        import torch
        print("✓ All required packages are installed")
        return True
    except ImportError as e:
        print(f"✗ Missing required package: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ['uploads', 'static', 'templates']
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}")
        else:
            print(f"✓ Directory exists: {directory}")

def main():
    """Main function to run the application"""
    print("=" * 50)
    print("StudyMate - AI-Powered PDF Learning Assistant")
    print("=" * 50)
    
    # Check if we're in the right directory
    if not os.path.exists('app.py'):
        print("✗ app.py not found. Please run this script from the StudyMate directory.")
        sys.exit(1)
    
    # Check requirements
    if not check_requirements():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    print("\n" + "=" * 50)
    print("Starting StudyMate Application...")
    print("=" * 50)
    print("🚀 Application will be available at: http://localhost:5000")
    print("📁 Upload your PDF files to get started!")
    print("⚡ Powered by IBM Granite 3.2 2B Instruct Model")
    print("=" * 50)
    
    # Start the Flask application
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n\n👋 StudyMate application stopped. Thank you for using StudyMate!")
    except Exception as e:
        print(f"\n✗ Error starting application: {e}")
        print("Please check the error message above and try again.")

if __name__ == "__main__":
    main()
