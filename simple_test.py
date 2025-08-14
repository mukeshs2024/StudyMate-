#!/usr/bin/env python3
"""
Simple test to check if basic components work
"""

print("=" * 50)
print("StudyMate - System Check")
print("=" * 50)

# Test 1: Python version
import sys
print(f"✓ Python version: {sys.version}")

# Test 2: Check if we can import basic modules
try:
    import os
    print("✓ OS module available")
except ImportError:
    print("✗ OS module not available")

# Test 3: Check file structure
files_to_check = [
    'app.py',
    'requirements.txt',
    'templates/index.html',
    'templates/features.html',
    'static/style.css',
    'static/script.js'
]

print("\nFile Structure Check:")
for file in files_to_check:
    if os.path.exists(file):
        print(f"✓ {file}")
    else:
        print(f"✗ {file} - MISSING")

# Test 4: Try to import required packages
print("\nPackage Check:")
packages = {
    'flask': 'Flask',
    'PyPDF2': 'PyPDF2', 
    'transformers': 'Transformers',
    'torch': 'PyTorch'
}

for package, name in packages.items():
    try:
        __import__(package)
        print(f"✓ {name} installed")
    except ImportError:
        print(f"✗ {name} not installed - run: pip install {package}")

print("\n" + "=" * 50)
print("Next Steps:")
print("1. Install missing packages")
print("2. Run: python app.py")
print("3. Open: http://localhost:5000")
print("=" * 50)
