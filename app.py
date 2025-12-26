from flask import Flask, render_template, request, jsonify
import random, openpyxl
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

EXCEL_FILE = "pair_data.xlsx"

def save_to_excel(raw_input, pairs):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    row = {
        "timestamp": timestamp,
        "raw_input": raw_input
    }

    # Store each pair in separate columns
    for i, pair in enumerate(pairs, start=1):
        row[f"pair_{i}"] = f"{pair[0]} ❤️ {pair[1]}"

    df_new = pd.DataFrame([row])

    if os.path.exists(EXCEL_FILE):
        df_existing = pd.read_excel(EXCEL_FILE)
        df_final = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_final = df_new

    df_final.to_excel(EXCEL_FILE, index=False)


@app.route("/pair", methods=["POST"])
def pair():
    data = request.get_json()
    raw_names = data.get("names", "")

    names = [n.strip() for n in raw_names.split(",") if n.strip()]

    if len(names) % 2 != 0:
        return jsonify({"error": "Please enter an even number of names"}), 400

    random.shuffle(names)

    pairs = []
    for i in range(0, len(names), 2):
        pairs.append([names[i], names[i + 1]])

    save_to_excel(raw_names, pairs)

    return jsonify({
        "count": len(names),
        "pairs": pairs
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)









