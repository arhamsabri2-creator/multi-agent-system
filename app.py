from flask import Flask, render_template, request
from dotenv import load_dotenv
import openai
import os
from orchestrator import run

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    article = None
    headlines = None
    topic = None

    if request.method == "POST":
        topic = request.form.get("topic")
        article, headlines = run(topic)

    return render_template("index.html", article=article, headlines=headlines, topic=topic)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)