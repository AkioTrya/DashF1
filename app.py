from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return {"status": "ok", "message": "Welcome to the F1 telemetry API!"}

if __name__ == "__main__":
    app.run(debug=True) 