from flask import Flask, request, jsonify, render_template

from chatbot import FAQChatbot

app = Flask(__name__)
bot = FAQChatbot("faqs.json")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json(silent=True) or {}
    user_message = (data.get("message") or "").strip()

    if not user_message:
        return jsonify({"answer": "Please type a question.", "confidence": 0}), 400

    answer, score, matched_question = bot.get_response(user_message)
    return jsonify({
        "answer": answer,
        "confidence": round(score, 3),
        "matched_question": matched_question,
    })


if __name__ == "__main__":
    app.run(debug=True, port=5000)
