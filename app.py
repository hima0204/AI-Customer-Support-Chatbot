from flask import Flask, render_template, request, jsonify
from chatbot_engine import get_response
from database import init_db, save_chat, get_all_chats

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/admin")
def admin():

    chats = get_all_chats()

    return render_template("admin.html", chats=chats)


@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"]
    bot_reply = get_response(user_message) or "I'm here to help."

    save_chat(user_message, bot_reply)

    return jsonify({"reply": bot_reply})


if __name__ == "__main__":
    app.run(debug=True)