from datetime import datetime

from flask import Flask, jsonify, render_template, request

# A Vercel a projekt gyökerében keresi az "app" nevű Flask példányt,
# és minden beérkező kérést ennek ad át (nincs szükség rewrites-re).
app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/hello")
def hello():
    return jsonify(
        message="Helló a Flask API-ból!",
        time=datetime.now().isoformat(timespec="seconds"),
    )


@app.route("/api/greet", methods=["POST"])
def greet():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()

    if not name:
        return jsonify(error="Hiányzik a név!"), 400

    return jsonify(message=f"Szia, {name}!")


if __name__ == "__main__":
    app.run(debug=True, port=5000)
