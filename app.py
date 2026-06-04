import os
from flask import Flask, render_template, request, jsonify, send_from_directory, session
from flask_caching import Cache
from flask_session import Session
from main import get_response

app = Flask(__name__)

# --- Configuration ---
app.config["SECRET_KEY"] = os.getenv("FLASK_SECRET_KEY", os.urandom(32))
app.config["SESSION_TYPE"] = "filesystem"
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_FILE_DIR"] = os.path.join(os.path.dirname(__file__), "flask_sessions")

# Ensure session directory exists
os.makedirs(app.config["SESSION_FILE_DIR"], exist_ok=True)

cache = Cache(config={"CACHE_TYPE": "simple"})
cache.init_app(app)
Session(app)


# --- Routes ---

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        user_input = data.get("message", "").strip()
        chat_log = data.get("chat_log", [])

        if not user_input:
            return jsonify({"error": "Empty message"}), 400

        response_text, audio_filename = get_response(user_input, chat_log)
        session["chat_log"] = chat_log

        return jsonify({
            "response": response_text,
            "chat_log": chat_log,
            "audio_file": audio_filename or ""
        })

    except Exception as e:
        app.logger.error(f"Chat error: {e}")
        return jsonify({"response": "An error occurred. Please try again.", "chat_log": []}), 500


@app.route("/audio/<filename>")
def serve_audio(filename):
    return send_from_directory(os.path.dirname(__file__), filename)


@app.route("/new_chat", methods=["POST"])
def new_chat():
    try:
        session.pop("chat_log", None)
        return jsonify({"response": "New chat session started.", "chat_log": []})
    except Exception as e:
        app.logger.error(f"New chat error: {e}")
        return jsonify({"response": "An error occurred.", "chat_log": []}), 500


if __name__ == "__main__":
    app.run(debug=False)
