from flask import Flask, request, jsonify

from config import gemini_model
from models import save_chat, get_chat_history

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({"message": "Gemini + MySQL API Running"})


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    prompt = data.get("prompt")

    if not prompt:
        return jsonify({"error": "Prompt is required"}), 400

    try:
        response = gemini_model.generate_content(prompt)
        answer = response.text

        save_chat(prompt, answer)

        return jsonify({
            "prompt": prompt,
            "response": answer
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/history", methods=["GET"])
def history():

    return jsonify(get_chat_history())


if __name__ == "__main__":
    app.run(debug=True)