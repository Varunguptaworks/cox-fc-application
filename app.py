from flask import Flask, render_template, request, redirect, url_for, flash
from openpyxl import Workbook, load_workbook
from pathlib import Path
from datetime import datetime
from urllib.parse import urlparse

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DATA_FILE = Path(__file__).with_name("cox_fan_submissions.xlsx")
HEADERS = ["Submitted At", "Account Username", "Account Link", "What Made You a Cox Fan", "Age"]

def valid_link(value):
    if not value:
        return True
    parsed = urlparse(value)
    return parsed.scheme in ("http", "https") and bool(parsed.netloc)

def save_submission(username, link, reason, age):
    if DATA_FILE.exists():
        workbook = load_workbook(DATA_FILE)
        sheet = workbook.active
    else:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Submissions"
        sheet.append(HEADERS)

    # Also repair the header if the workbook was created/edited manually.
    if sheet.max_row == 1 and sheet.cell(1, 1).value is None:
        sheet.append(HEADERS)

    sheet.append([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), username, link, reason, age])
    workbook.save(DATA_FILE)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        link = request.form.get("account_link", "").strip()
        reason = request.form.get("reason", "").strip()
        age_raw = request.form.get("age", "").strip()

        if not username or not reason or not age_raw:
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("index"))

        try:
            age = int(age_raw)
            if age < 1 or age > 120:
                raise ValueError
        except ValueError:
            flash("Please enter a valid age between 1 and 120.", "error")
            return redirect(url_for("index"))

        if not valid_link(link):
            flash("Please enter a valid link beginning with http:// or https://.", "error")
            return redirect(url_for("index"))

        try:
            save_submission(username, link, reason, age)
        except PermissionError:
            flash("The Excel file is open. Close it and submit again.", "error")
            return redirect(url_for("index"))

        return render_template("success.html")

    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
