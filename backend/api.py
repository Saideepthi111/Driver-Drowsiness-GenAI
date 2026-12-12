from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Current driver data
driver_data = {
    "status": "ALERT",
    "drowsiness_score": 0,
    "blink_count": 0,
    "yawn_count": 0,
    "safety_message": "You currently appear alert. Keep monitoring your fatigue levels."
}


# --------------------------------
# GET CURRENT DRIVER STATUS
# --------------------------------

@app.route("/api/status", methods=["GET"])
def get_status():
    return jsonify(driver_data)


# --------------------------------
# UPDATE DRIVER DATA
# --------------------------------

@app.route("/api/update", methods=["POST"])
def update_status():

    data = request.get_json()

    driver_data["status"] = data.get(
        "status",
        driver_data["status"]
    )

    driver_data["drowsiness_score"] = data.get(
        "drowsiness_score",
        driver_data["drowsiness_score"]
    )

    driver_data["blink_count"] = data.get(
        "blink_count",
        driver_data["blink_count"]
    )

    driver_data["yawn_count"] = data.get(
        "yawn_count",
        driver_data["yawn_count"]
    )

    driver_data["safety_message"] = data.get(
        "safety_message",
        driver_data["safety_message"]
    )

    print("Driver data updated:", driver_data)

    return jsonify({
        "message": "Driver data updated successfully",
        "data": driver_data
    })


# --------------------------------
# TEST DROWSINESS
# --------------------------------

@app.route("/api/test-drowsy", methods=["GET"])
def test_drowsy():

    driver_data["status"] = "DROWSY"
    driver_data["drowsiness_score"] = 3
    driver_data["blink_count"] = 5
    driver_data["yawn_count"] = 2

    driver_data["safety_message"] = (
        "Warning: You appear drowsy. "
        "Please take a break before continuing your journey."
    )

    return jsonify(driver_data)


# --------------------------------
# RESET
# --------------------------------

@app.route("/api/reset", methods=["GET"])
def reset():

    driver_data["status"] = "ALERT"
    driver_data["drowsiness_score"] = 0
    driver_data["blink_count"] = 0
    driver_data["yawn_count"] = 0

    driver_data["safety_message"] = (
        "You currently appear alert. "
        "Keep monitoring your fatigue levels."
    )

    return jsonify(driver_data)


# --------------------------------
# START SERVER
# --------------------------------

if __name__ == "__main__":
    app.run(
        debug=True,
        port=5000,
        use_reloader=False
    )