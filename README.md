# 💖 Pair Guessing Game

A fun web-based pair guessing game that matches names into pairs using a Flask backend and a simple interactive UI.

## 🔹 Features
- Enter names separated by commas
- Generates random pairs
- Animated reveal for better experience
- Stores pairing history in an Excel file
- Built for learning full-stack and data handling basics

## 🔹 Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Flask)
- Data Storage: Excel (pandas, openpyxl)

## 🔹 How It Works
1. User enters an even number of names
2. Backend shuffles and pairs the names
3. Pairs are returned as JSON
4. Results are displayed one by one on the UI
5. Pairing data is saved to an Excel file

## 🔹 Run Locally
```bash
pip install -r requirements.txt
python app.py
