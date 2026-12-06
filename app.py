from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def index():
    return jsonify({
        "nombre": "Jairo Gomez",
        "cancion_favorita": "Breathe!"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)

