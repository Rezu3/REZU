import os
import uuid
from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "change-this-secret-key-please"

UPLOAD_FOLDER = os.path.join("static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "gif", "webp"}
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        data = {}

        # ---- Simple text fields ----
        simple_fields = [
            "name", "mobile", "email", "address", "pin",
            "father", "mother", "husband", "dob", "gender",
            "nationality", "marital", "category", "religion",
            "blood", "aadhaar", "pan", "voter", "languages",
            "objective"
        ]
        for f in simple_fields:
            data[f] = request.form.get(f, "").strip()

        # ---- Education rows ----
        exams = request.form.getlist("exam[]")
        years = request.form.getlist("year[]")
        boards = request.form.getlist("board[]")
        percents = request.form.getlist("percent[]")
        education = []
        for e, y, b, p in zip(exams, years, boards, percents):
            if e.strip() or y.strip() or b.strip() or p.strip():
                education.append({
                    "exam": e.strip(),
                    "year": y.strip(),
                    "board": b.strip(),
                    "percent": p.strip(),
                })
        data["education"] = education

        # ---- Experience rows ----
        exp_org = request.form.getlist("exp_org[]")
        exp_role = request.form.getlist("exp_role[]")
        exp_year = request.form.getlist("exp_year[]")
        experience = []
        for o, r, y in zip(exp_org, exp_role, exp_year):
            if o.strip() or r.strip() or y.strip():
                experience.append({
                    "org": o.strip(),
                    "role": r.strip(),
                    "year": y.strip(),
                })
        data["experience"] = experience

        # ---- Strengths ----
        strengths = [s.strip() for s in request.form.getlist("strength[]") if s.strip()]
        data["strengths"] = strengths

        # ---- Photo upload ----
        photo_path = ""
        file = request.files.get("photo")
        if file and file.filename and allowed_file(file.filename):
            ext = file.filename.rsplit(".", 1)[1].lower()
            unique = f"{uuid.uuid4().hex}.{ext}"
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], unique))
            photo_path = f"uploads/{unique}"
        data["photo"] = photo_path

        # Save in session so CV page can render
        session["cv_data"] = data
        return redirect(url_for("cv"))

    return render_template("index.html")


@app.route("/cv")
def cv():
    data = session.get("cv_data")
    if not data:
        return redirect(url_for("index"))
    return render_template("cv.html", d=data)


if __name__ == "__main__":
    app.run(debug=True)
