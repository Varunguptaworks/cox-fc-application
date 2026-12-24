from flask import Flask, render_template, request, redirect, url_for, flash
import json, os
from urllib.request import Request, urlopen

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "change-this-secret-key")
GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbwWVUhdXex_Fth2I1Y1Y0ZWoZ1fxqQh6-WMl9CY-QCyc_FKP95su4lUiIVJs1y7bPx20/exec"
GOOGLE_SCRIPT_SECRET = os.environ.get("GOOGLE_SCRIPT_SECRET", "cox-fc-secret-2026")

def send_to_google_sheets(payload):
    payload["secret"] = GOOGLE_SCRIPT_SECRET
    req = Request(GOOGLE_SCRIPT_URL, data=json.dumps(payload).encode("utf-8"),
                  headers={"Content-Type": "application/json"}, method="POST")
    with urlopen(req, timeout=25) as response:
        result = response.read().decode("utf-8", errors="replace")
    if "Success" not in result:
        raise RuntimeError("Google Sheets did not confirm the save")

@app.route("/")
def home():
    return redirect(url_for("application_form"))

@app.route("/cox-fc-application-form", methods=["GET", "POST"])
def application_form():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        link = request.form.get("account_link", "").strip()
        reason = request.form.get("reason", "").strip()
        age_raw = request.form.get("age", "").strip()
        if not username or not reason or not age_raw:
            flash("Please fill in all required fields.", "error")
            return redirect(url_for("application_form"))
        try:
            age = int(age_raw)
            if age < 1 or age > 120:
                raise ValueError
        except ValueError:
            flash("Please enter a valid age between 1 and 120.", "error")
            return redirect(url_for("application_form"))
        if link and not (link.startswith("http://") or link.startswith("https://")):
            flash("Please enter a valid account link beginning with http:// or https://.", "error")
            return redirect(url_for("application_form"))
        try:
            send_to_google_sheets({"username": username, "account_link": link,
                                   "reason": reason, "age": age})
        except Exception:
            app.logger.exception("Could not save application to Google Sheets")
            flash("Your application could not be saved. Please try again later.", "error")
            return redirect(url_for("application_form"))
        return render_template("success.html")
    return render_template("index.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
