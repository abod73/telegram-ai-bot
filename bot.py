from flask import Flask, request

import requests

import openai

import os

app = Flask(__name__)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

openai.api_key = OPENAI_API_KEY

TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

def send_message(chat_id, text):

    url = f"{TELEGRAM_API_URL}/sendMessage"

    payload = {"chat_id": chat_id, "text": text}

    requests.post(url, json=payload)

@app.route("/", methods=["POST", "GET"])

def index():

    if request.method == "POST":

        data = request.get_json()

        if "message" in data:

            chat_id = data["message"]["chat"]["id"]

            user_message = data["message"].get("text", "")

            if user_message.startswith("/start"):

                welcome_text = (

                    "مرحبًا! 👋\n"

                    "أنا بوت ذكاء اصطناعي.\n"

                    "أرسل لي أي سؤال أو رسالة وسأرد عليك باستخدام GPT.\n"

                    "جرب الآن!"

                )

                send_message(chat_id, welcome_text)

            elif user_message:

                try:

                    response = openai.ChatCompletion.create(

                        model="gpt-5",  # أو "gpt-4"

                        messages=[{"role": "user", "content": user_message}]

                    )

                    bot_reply = response["choices"][0]["message"]["content"]

                except Exception as e:

                    bot_reply = f"عذرًا، حدث خطأ: {e}"

                send_message(chat_id, bot_reply)

        return {"ok": True}

    return "بوت الذكاء الاصطناعي يعمل 🚀"

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))

