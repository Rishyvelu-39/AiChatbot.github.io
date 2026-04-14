from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

OPENROUTER_API_KEY = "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"

# Simple memory storage
chat_history = []

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    if not user_message:
        return jsonify({"reply": "Please enter a message."})

    chat_history.append({"role": "user", "content": user_message})

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "openai/gpt-3.5-turbo",
                "messages": chat_history
            }
        )
        response.raise_for_status()  # Raise error for bad status
        data = response.json()

        bot_reply = data["choices"][0]["message"]["content"]

        chat_history.append({"role": "assistant", "content": bot_reply})

        return jsonify({"reply": bot_reply})
    except requests.exceptions.RequestException as e:
        return jsonify({"reply": f"Error communicating with AI: {str(e)}"})
    except KeyError:
        return jsonify({"reply": "Error parsing AI response."})

if __name__ == "__main__":
    app.run(debug=True)