from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def chatbot_reply(user_message):
    msg = user_message.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! How can I help you?"

    elif "your name" in msg:
        return "I am a simple chatbot."

    elif "help" in msg:
        return "I can answer basic questions."

    elif "artificial intelligence" in msg:
        return ("Artificial Intelligence is a branch of computer science that "
                "enables machines to perform tasks that require human intelligence, "
                "such as learning, reasoning, and problem solving.")

    elif "machine learning" in msg:
        return ("Machine learning is a subset of AI that allows systems to learn "
                "from data and improve performance without being explicitly programmed.")

    elif "python used for" in msg or "python" in msg:
        return ("Python is used for web development, data analysis, artificial "
                "intelligence, automation, and scientific computing.")

    elif "capital of india" in msg:
        return "The capital of India is New Delhi."

    elif "25 + 45" in msg:
        return "25 + 45 equals 70."

    elif "ai chatbot" in msg:
        return ("An AI chatbot is a software application that uses artificial "
                "intelligence to interact with users through natural language conversations.")

    elif "how are you" in msg:
        return "I'm doing well! How can I assist you today?"

    elif "bye" in msg:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I didn't understand that."


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message")
    reply = chatbot_reply(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
