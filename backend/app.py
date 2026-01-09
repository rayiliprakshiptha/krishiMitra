from flask import Flask, request, jsonify
from flask_cors import CORS
import openai, os

# Replace this with your actual OpenAI API key
openai.api_key = "YOUR_OPENAI_API_KEY_HERE"

app = Flask(__name__)
CORS(app)  # Allow frontend to access backend

# Home route to test backend
@app.route('/')
def home():
    return "Welcome to KrishiMitra Backend — Flask is running successfully!"

# /ask route to get AI answers
@app.route('/ask', methods=['POST'])
def ask_ai():
    data = request.get_json()
    question = data.get("question", "")

    if not question:
        return jsonify({"answer": "Please ask a valid question!"})

    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=question,
            max_tokens=200
        )
        answer = response.choices[0].text.strip()
        return jsonify({"answer": answer})
    except Exception as e:
        return jsonify({"answer": f"Error: {str(e)}"})

# Run Flask app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
