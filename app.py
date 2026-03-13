from flask import Flask, render_template, request
import PyPDF2
import docx2txt
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

required_skills = [
    "python",
    "machine learning",
    "sql",
    "java",
    "html",
    "css",
    "javascript"
]

def extract_text(filepath):
    text = ""
    if filepath.endswith(".pdf"):
        with open(filepath, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            for page in reader.pages:
                text += page.extract_text()
    elif filepath.endswith(".docx"):
        text = docx2txt.process(filepath)
    return text.lower()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload")
def upload():
    return render_template("upload.html")


@app.route("/creators")
def creators():
    return render_template("creators.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["resume"]
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)
    text = extract_text(filepath)
    matched = []
    for skill in required_skills:
        if skill in text:
            matched.append(skill)
    score = int((len(matched) / len(required_skills)) * 100)
    missing = list(set(required_skills) - set(matched))
    return render_template(
        "result.html",
        score=score,
        matched=matched,
        missing=missing
    )


if __name__ == "__main__":
    app.run(debug=True)