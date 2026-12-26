from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    photos = [
        "/static/photos/supru_01.jpeg",
        "/static/photos/supru_02.jpeg",
        "/static/photos/supru_03.jpeg",
        "/static/photos/supru_04.jpeg",
        "/static/photos/supru_05.jpeg",
        "/static/photos/supru_06.jpeg",
        "/static/photos/supru_07.jpeg",
        "/static/photos/supru_08.jpeg",
        "/static/photos/supru_09.jpeg",
        "/static/photos/supru_10.jpeg"
    ]
    return render_template("index.html", photos=photos)

@app.post("/unlock")
def unlock():
    answer = (request.json or {}).get("answer", "").strip().casefold()
    return (jsonify(ok=True), 200) if answer == "supru" else (jsonify(ok=False), 401)

@app.post("/flower")
def flower():
    answer = (request.json or {}).get("answer", "").strip().casefold()
    return (jsonify(ok=True), 200) if answer in {"sunflower", "sunflowers"} else (jsonify(ok=False), 401)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
