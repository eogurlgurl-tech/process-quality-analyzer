from flask import Flask, render_template, request
import os

from analyzer.parser import NoiseParser

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

parser = NoiseParser()


@app.route("/")
def index():

    return render_template(
        "index.html",
        analysis=None
    )


@app.route("/analyze", methods=["POST"])
def analyze():

    if "file" not in request.files:
        return "파일이 없습니다."

    file = request.files["file"]

    if file.filename == "":
        return "파일을 선택하세요."

    filepath = os.path.join(
        app.config["UPLOAD_FOLDER"],
        file.filename
    )

    file.save(filepath)

    analysis = parser.parse(filepath)

    return render_template(
        "index.html",
        analysis=analysis
    )


if __name__ == "__main__":

    app.run(debug=True)