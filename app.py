from flask import Flask, render_template, request
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import os

app = Flask(__name__)

# Use a local sqlite database file so the bot's trained data persists between restarts
DB_FILENAME = "database.sqlite3"
DB_URI = f"sqlite:///{DB_FILENAME}"

englishBot = ChatBot(
    "Chatterbot",
    storage_adapter="chatterbot.storage.SQLStorageAdapter",
    database_uri=DB_URI
)
trainer = ChatterBotCorpusTrainer(englishBot)

# Train only if the database does not already exist (avoid retraining on every start)
if not os.path.exists(DB_FILENAME):
    trainer.train("chatterbot.corpus.english")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get")
def get_bot_response():
    userText = request.args.get('msg')
    return str(englishBot.get_response(userText))

if __name__ == "__main__":
    # Bind to host/port from environment for cloud deploys (Heroku/Render/etc.)
    port = int(os.environ.get("PORT", 5000))
    host = os.environ.get("HOST", "0.0.0.0")
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host=host, port=port, debug=debug)
