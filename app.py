from flask import Flask, request, jsonify, render_template
import google.generativeai as genai
import os

app = Flask(__name__)

# 🔑 Replace with your Google Gemini API Key
API_KEY = "AIzaSyB3QVRd_krgygIM4C3Y1kXNMbdolJ1iNeI"
genai.configure(api_key=API_KEY)

# Load Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_msg = request.json["message"]
    response = model.generate_content(f"You are a supportive mental health assistant. Respond kindly:\nUser: {user_msg}")
    return jsonify({"reply": response.text})

if __name__ == "_main_":
    app.run(debug=True)