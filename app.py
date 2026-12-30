from flask import Flask, send_from_directory
app = Flask(__name__)

@app.get("/")
def home():
    return {"status": "ok", "message": "Welcome to the F1 telemetry API!"}

@app.get("/telemetry/<driver>")
def telemetry(driver):
    if driver not in ["ANT", "RUS"]:
        return {"error": "driver not found"}, 404
    return send_from_directory("data/f1", f"{driver.lower()}_telemetry.json")

if __name__ == "__main__":
    app.run(debug=True)