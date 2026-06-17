from flask import Flask, render_template, request
import os
from analyzer.parser import analyze_file

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():

    if "file" not in request.files:
        return "파일이 없습니다."

    file = request.files["file"]

    if file.filename == "":
        return "파일을 선택하세요."

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(filepath)

    summary = analyze_file(filepath)

    return render_template(
        "index.html",
        summary=summary
    )


if __name__ == "__main__":
    app.run(debug=True)