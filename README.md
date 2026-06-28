📌 Project Overview

This project detects whether a URL is Safe or Unsafe (Phishing) using a hybrid approach that combines:

Quantum Feature Processing using PennyLane
Random Forest Machine Learning Classifier
URL Feature Extraction
Parallel Processing for Faster Prediction

The system extracts features from URLs, processes them through a quantum circuit, and uses a Random Forest model to classify phishing websites.

🎯 Problem Statement

Phishing websites are designed to steal sensitive information such as:

Usernames
Passwords
Banking Details
Credit Card Information

Traditional detection methods can miss newly generated phishing URLs. This project uses quantum-inspired computation with machine learning to improve detection capabilities.

🚀 Features

✅ Safe / Unsafe URL Detection

✅ Quantum Circuit Feature Processing

✅ Random Forest Classification

✅ Multiprocessing Support

✅ Quantum State Caching

✅ Large Dataset Handling

✅ CSV Result Export

🛠️ Technologies Used
Python
PennyLane
NumPy
Pandas
Scikit-Learn
Random Forest
Multiprocessing
Quantum Computing Concepts
📂 Project Structure
Quantum-Phishing-Detection/
│
├── dataset.csv
├── input_urls.csv
├── results_rf.csv
│
├── generate_large_data.py
├── generate_input_urls.py
├── randomforest.py
│
├── quantum_cache_rf/
│   └── states/
│
├── README.md
└── requirements.txt
⚙️ URL Features Used

The model extracts the following features:

Feature	Description
Length	Total URL Length
Has @	Presence of @ Symbol
Number of Dots	Count of "."
HTTPS	Whether URL uses HTTPS

Example:

https://google.com/login

Extracted Features:

Length = 24
Has @ = 0
Number of Dots = 1
HTTPS = 1
⚛️ Quantum Processing

The project uses PennyLane's quantum simulator:

qml.device("default.qubit", wires=4)

Quantum operations:

RY Encoding
CZ Entanglement
Probability Measurement

The circuit converts classical URL features into quantum state probabilities.

🤖 Machine Learning Model

Algorithm:

Random Forest Classifier

Parameters:

n_estimators = 200
max_depth = 15

The model learns phishing patterns from extracted URL features.

📊 Dataset

Dataset contains:

Column
length
has_at
num_dots
https
label

Labels:

0 → Safe
1 → Unsafe (Phishing)
▶️ Installation
Clone Repository
git clone https://github.com/yourusername/Quantum-Phishing-Detection.git
cd Quantum-Phishing-Detection
Install Dependencies
pip install -r requirements.txt
Required Libraries
pip install pandas numpy scikit-learn pennylane
▶️ Running the Project
Generate Dataset
python generate_large_data.py
Generate Input URLs
python generate_input_urls.py
Run Detection
python randomforest.py \
--input input_urls.csv \
--dataset dataset.csv \
--output results_rf.csv
📈 Output Example

Input:

https://secure.net/login

Output:

Safe

Input:

http://bank-fake.net/account

Output:

Unsafe

Generated CSV:

URL	Quantum Score	Prediction
URL1	0.91	Safe
URL2	0.22	Unsafe
🔬 Workflow
URL Input
    ↓
Feature Extraction
    ↓
Quantum Circuit Encoding
    ↓
Quantum Probability Generation
    ↓
Random Forest Prediction
    ↓
Safe / Unsafe Classification
📊 Results

The system provides:

Random Forest Accuracy
Quantum Probability Score
Safe URL Count
Unsafe URL Count
execution time

AUTHOR 

ARUN S R
