from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

app = Flask(__name__)
CORS(app)

# Initialize OpenAI client with API key from .env
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Route to render the frontend (index.html)
@app.route("/")
def home():
    return render_template("index.html")

# Route that connects frontend chat to backend
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    query = data.get("message", "")

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or gpt-3.5-turbo if you prefer
        messages=[
            {"role": "system", "content": "You are an AI tutor specialized in CA & CMA (Inter + Final), exams, sums, step-by-step solutions, practical work, articleship, and professional queries."},
            {"role": "user", "content": query}
        ]
    )

    return jsonify({"reply": response.choices[0].message.content})

if __name__ == "__main__":
    app.run(debug=True)
